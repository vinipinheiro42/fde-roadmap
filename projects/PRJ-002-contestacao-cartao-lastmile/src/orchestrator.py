"""Orquestrador deterministico da consulta de contestacao.

Junta status do legado, transacoes com RLS, politica citada e a classificacao
de fraude gravada. Nao chama modelo de linguagem. Logs passam pela redacao de PII.
"""

from __future__ import annotations

import importlib.util
import re
import sys
import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Dict, List, Optional

HERE = Path(__file__).resolve().parent
PROJECT = HERE.parent
REPO = PROJECT.parents[1]

for extra in (
    REPO / "quick-tools" / "PRJ-001-QT-003-py-pdf-rag-retriever",
    REPO / "quick-tools" / "PRJ-001-QT-005-py-orchestrator-router",
    REPO / "quick-tools" / "PRJ-002-QT-004-day2-observability",
    HERE,
):
    if str(extra) not in sys.path:
        sys.path.insert(0, str(extra))

from dispute_client import DisputeStatus, StaticDisputeClient  # noqa: E402
from fraud_check import classify_fraud  # noqa: E402
from metrics import MetricsRegistry  # noqa: E402
from rag_pipeline import HybridRuleRetriever  # noqa: E402
from sql_rls import CardRepository  # noqa: E402


def _load_vpc_pii_gateway():
    path = REPO / "quick-tools" / "PRJ-001-QT-005-py-orchestrator-router" / "orchestrator.py"
    spec = importlib.util.spec_from_file_location("prj001_orchestrator", path)
    if spec is None or spec.loader is None:
        raise ImportError("nao foi possivel carregar PRJ-001-QT-005")
    module = importlib.util.module_from_spec(spec)
    sys.modules["prj001_orchestrator"] = module
    spec.loader.exec_module(module)
    return module.VpcPiiGateway


VpcPiiGateway = _load_vpc_pii_gateway()

DISPUTE_RE = re.compile(r"\bDSP-\d{4}-\d{3}\b")
CUSTOMER_RE = re.compile(r"\b(?:AUR|SER)-C\d{3}\b")


@dataclass
class AttendRequest:
    question: str
    user_id: str
    customer_id: Optional[str] = None
    dispute_id: Optional[str] = None


@dataclass
class AttendResponse:
    answer: str
    tools_called: List[str]
    citations: List[str]
    degraded_mode: bool
    rls_denied: bool
    abstained: bool
    fraud: Dict[str, Any]
    log_line: str
    latency_ms: float
    details: Dict[str, Any] = field(default_factory=dict)


class DisputeOrchestrator:
    def __init__(
        self,
        repo: CardRepository,
        dispute_client: Any,
        policy_dir: Optional[Path] = None,
        metrics: Optional[MetricsRegistry] = None,
        pii_gateway: Optional[VpcPiiGateway] = None,
    ) -> None:
        self.repo = repo
        self.dispute_client = dispute_client
        self.retriever = HybridRuleRetriever.from_directory(policy_dir or (PROJECT / "policy"), min_score=0.18)
        self.metrics = metrics or MetricsRegistry()
        self.pii = pii_gateway or VpcPiiGateway()

    def handle(self, req: AttendRequest) -> AttendResponse:
        t0 = time.perf_counter()
        inbound = self.pii.sanitize_for_llm(req.question)
        question = inbound.sanitized_text
        dispute_id = req.dispute_id or _first(DISPUTE_RE, question.upper())
        customer_id = req.customer_id or _first(CUSTOMER_RE, question.upper())

        tools: List[str] = []
        parts: List[str] = []
        citations: List[str] = []
        degraded = False
        rls_denied = False
        abstained = False
        fraud_info = classify_fraud(None)
        dispute_row = None

        if dispute_id:
            dispute_row = self.repo.get_dispute(req.user_id, dispute_id)
            if dispute_row is None:
                rls_denied = True
            else:
                customer_id = customer_id or dispute_row.customer_id
        elif customer_id:
            dispute_row = self.repo.find_dispute_for_customer(req.user_id, customer_id)
            if dispute_row:
                dispute_id = dispute_row.dispute_id

        wants_status = bool(dispute_id) or any(
            k in question.lower() for k in ("status", "contestacao", "contestação", "andamento", "pe esta", "pé está")
        )
        wants_tx = bool(customer_id) or any(k in question.lower() for k in ("compra", "transacao", "transação", "valor"))
        wants_policy = any(
            k in question.lower()
            for k in ("prazo", "documento", "politica", "política", "alcada", "alçada", "regra", "fraude")
        )
        wants_fraud = any(k in question.lower() for k in ("fraude", "fraud", "nao reconhec", "não reconhec"))

        if not (wants_status or wants_tx or wants_policy or wants_fraud):
            wants_status = True
            wants_tx = True
            wants_policy = True

        if wants_status and dispute_id and not rls_denied:
            tools.append("legacy_soap")
            live: DisputeStatus = self.dispute_client.get_status(dispute_id)
            if live.degraded:
                degraded = True
                parts.append(
                    f"Sistema legado de contestacoes indisponivel ({live.fallback_reason}). "
                    "Nao ha status ao vivo; nao inventar andamento."
                )
            elif live.status == "NOT_FOUND":
                parts.append(f"Contestacao {dispute_id} nao encontrada no legado.")
            else:
                parts.append(
                    f"Status da contestacao {live.dispute_id}: {live.status} "
                    f"(aberta em {live.opened_at}, prazo {live.due_at})."
                )
                fraud_info = classify_fraud(live.kind)
        elif wants_status and rls_denied:
            tools.append("sql_rls")
            parts.append("Sem acesso a esta contestacao no escopo autenticado do atendente.")
        elif wants_status and dispute_row is None and customer_id:
            parts.append(f"Cliente {customer_id} nao tem contestacao visivel neste escopo.")

        if wants_tx and customer_id:
            tools.append("sql_rls")
            txns = self.repo.list_transactions(req.user_id, customer_id)
            if not txns:
                rls_denied = True
                parts.append(
                    f"Nenhuma transacao visivel para {customer_id} no escopo do atendente {req.user_id}."
                )
            else:
                summary = ", ".join(f"{t.txn_id} {t.merchant} R$ {t.amount_brl:.2f}" for t in txns)
                parts.append(f"Transacoes visiveis de {customer_id}: {summary}.")

        if wants_fraud:
            tools.append("fraud_check")
            if rls_denied:
                parts.append("Classificacao de fraude nao pode ser lida fora do escopo.")
            elif dispute_row is None and not degraded:
                fraud_info = classify_fraud(None)
                parts.append(fraud_info["message"])
            elif degraded and not fraud_info["known"] and dispute_row is not None:
                fraud_info = classify_fraud(dispute_row.kind)
                parts.append(
                    "Legado ao vivo indisponivel; classificacao abaixo vem do registro interno, "
                    "nao de um status inventado. " + fraud_info["message"]
                )
            else:
                if not fraud_info["known"] and dispute_row is not None:
                    fraud_info = classify_fraud(dispute_row.kind)
                parts.append(fraud_info["message"])

        if wants_policy:
            tools.append("rag_policy")
            rag = self.retriever.search(question, state="BR", top_k=2)
            if rag.abstained or not rag.hits:
                abstained = True
                parts.append("A politica indexada nao tem trecho suficiente para esta pergunta.")
            else:
                hit = rag.hits[0]
                citations.append(hit.citation)
                parts.append(f"Politica {hit.citation}: {hit.chunk.content}")

        if not parts:
            abstained = True
            parts.append("Pedido fora do escopo da consulta de contestacao.")

        draft = " ".join(parts)
        outbound = self.pii.sanitize_for_llm(draft)
        answer = outbound.sanitized_text
        log_line = self.pii.sanitize_for_llm(
            f"user={req.user_id} q={req.question} answer={answer}"
        ).sanitized_text

        latency_ms = round((time.perf_counter() - t0) * 1000, 3)
        self.metrics.observe("attend", latency_ms, error=False, degraded=degraded)

        return AttendResponse(
            answer=answer,
            tools_called=tools,
            citations=citations,
            degraded_mode=degraded,
            rls_denied=rls_denied,
            abstained=abstained,
            fraud=fraud_info,
            log_line=log_line,
            latency_ms=latency_ms,
            details={"dispute_id": dispute_id, "customer_id": customer_id, "pii_in": inbound.total_pii_found},
        )


def _first(pattern: re.Pattern[str], text: str) -> Optional[str]:
    match = pattern.search(text)
    return match.group(0) if match else None


def build_lab_orchestrator(db_path: Path, dispute_client: Any) -> DisputeOrchestrator:
    return DisputeOrchestrator(CardRepository.from_sqlite(db_path), dispute_client)
