"""PRJ-001-QT-005 — Orquestrador e Tool Router (Semana 2).

Roda dentro da VPC do cliente, conectando os 4 blocos da Semana 1:
- PRJ-001-QT-004 (Rust PII Gateway): fronteira obrigatoria antes e depois de qualquer
  chamada ao LLM externo (tokenizacao na ida + re-hidratacao ou redacao na volta).
- PRJ-001-QT-001 (Adapter Go REST->SOAP): status vivo da apolice com Circuit Breaker,
  timeout rigido e modo degradado (nunca trava o atendimento).
- PRJ-001-QT-002 (Conector Python SQL + RLS): valores exatos e isolamento por usuario/estado.
- PRJ-001-QT-003 (Retriever Python RAG): regras estaduais com citacao obrigatoria e abstencao.
"""

from __future__ import annotations

import json
import re
import subprocess
import sys
import time
import uuid
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

REPO_ROOT = Path(__file__).resolve().parents[2]
QT_SQL_DIR = REPO_ROOT / "quick-tools" / "PRJ-001-QT-002-py-sql-rls-connector"
QT_RAG_DIR = REPO_ROOT / "quick-tools" / "PRJ-001-QT-003-py-pdf-rag-retriever"
QT_RUST_DIR = REPO_ROOT / "quick-tools" / "PRJ-001-QT-004-rust-pii-gateway"

for p in (str(QT_SQL_DIR), str(QT_RAG_DIR)):
    if p not in sys.path:
        sys.path.insert(0, p)

from db_rls import ClaimSummary, ClaimsRepository, create_seeded_db  # type: ignore  # noqa: E402
from rag_pipeline import HybridRuleRetriever  # type: ignore  # noqa: E402


# --- 1. Fronteira de PII (Rust Gateway + Cofre de Tokens na VPC) ---

_CPF_RE = re.compile(r"\b\d{3}\.\d{3}\.\d{3}-\d{2}\b")
_CARD_RE = re.compile(r"\b(?:\d{4}[ -]?){3}\d{4}\b")
_EMAIL_RE = re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")
_PHONE_RE = re.compile(r"(?:\+55\s?)?(?:\(\d{2}\)|\b\d{2})\s?9\d{4}-?\d{4}\b")


@dataclass
class PiiBoundaryResult:
    sanitized_text: str
    tokens: Dict[str, str]
    rust_trace_id: Optional[str]
    rust_latency_us: int
    total_pii_found: int
    engine: str  # "rust-binary" | "python-fallback"


class VpcPiiGateway:
    """Executa o binario Rust (PRJ-001-QT-004) na fronteira da VPC e gerencia o cofre local de tokens."""

    def __init__(self, rust_binary: Optional[Path] = None) -> None:
        default_bin = QT_RUST_DIR / "target" / "release" / "rust-pii-gateway"
        self.rust_binary = rust_binary or default_bin

    def _extract_vault_tokens(self, text: str) -> Tuple[str, Dict[str, str]]:
        vault: Dict[str, str] = {}
        counters = {"CPF": 0, "CARD": 0, "EMAIL": 0, "PHONE": 0}
        result = text

        for label, pattern in (
            ("CPF", _CPF_RE),
            ("CARD", _CARD_RE),
            ("EMAIL", _EMAIL_RE),
            ("PHONE", _PHONE_RE),
        ):
            def _repl(match: re.Match[str], lbl: str = label) -> str:
                counters[lbl] += 1
                token = f"[{lbl}_{counters[lbl]}]"
                vault[token] = match.group(0)
                return token

            result = pattern.sub(_repl, result)
        return result, vault

    def sanitize_for_llm(self, text: str) -> PiiBoundaryResult:
        """Tokeniza na VPC e valida no binario Rust que ZERO PII cru atravessa a fronteira."""
        tokenized, vault = self._extract_vault_tokens(text)

        if self.rust_binary.exists():
            proc = subprocess.run(
                [str(self.rust_binary), "--stdin"],
                input=text,
                text=True,
                capture_output=True,
                check=True,
                timeout=2.0,
            )
            payload = json.loads(proc.stdout.strip())
            # Segunda checagem no binario Rust sobre o texto ja tokenizado: tem que dar 0 PII!
            verify = subprocess.run(
                [str(self.rust_binary), "--stdin"],
                input=tokenized,
                text=True,
                capture_output=True,
                check=True,
                timeout=2.0,
            )
            verify_payload = json.loads(verify.stdout.strip())
            if verify_payload["audit"]["total"] > 0:
                # Fail-safe: se algum PII escapou da tokenizacao, usa a saida redigida pura do Rust.
                tokenized = payload["redacted_text"]
            return PiiBoundaryResult(
                sanitized_text=tokenized,
                tokens=vault,
                rust_trace_id=payload["audit"]["trace_id"],
                rust_latency_us=int(payload["audit"]["latency_us"]),
                total_pii_found=int(payload["audit"]["total"]),
                engine="rust-binary",
            )

        return PiiBoundaryResult(
            sanitized_text=tokenized,
            tokens=vault,
            rust_trace_id=f"trc-py-{uuid.uuid4().hex[:8]}",
            rust_latency_us=0,
            total_pii_found=len(vault),
            engine="python-fallback",
        )

    def apply_egress_policy(self, text: str, vault: Dict[str, str], user_role: str) -> str:
        """Na volta (LLM -> Usuario), decide dentro da VPC entre re-hidratar ou manter mascarado."""
        out = text
        for token, raw_value in vault.items():
            if token not in out:
                continue
            if user_role == "supervisor_national":
                # Supervisor autorizado pode ver dado parcialmente mascarado (ou re-hidratado conforme politica)
                if token.startswith("[CPF_"):
                    out = out.replace(token, f"***.{raw_value[4:11]}-**")
                elif token.startswith("[CARD_"):
                    out = out.replace(token, f"****-****-****-{raw_value[-4:]}")
                else:
                    out = out.replace(token, raw_value)
            else:
                # Atendente comum nunca recebe PII cru de volta no chat
                label = token.split("_")[0].lstrip("[")
                out = out.replace(token, f"[{label}_REDACTED]")
        return out

    @staticmethod
    def contains_raw_pii(text: str) -> bool:
        return any(p.search(text) for p in (_CPF_RE, _CARD_RE, _EMAIL_RE, _PHONE_RE))


# --- 2. Cliente do Adapter Go REST->SOAP (com Circuit Breaker e Modo Degradado) ---

@dataclass
class ErpPolicyStatus:
    policy_id: str
    status: str
    plan: str
    state: str
    active: bool
    degraded: bool = False
    fallback_reason: Optional[str] = None
    idempotency_key: str = ""


class ErpSoapAdapterClient:
    """Espelho deterministico do contrato do PRJ-001-QT-001 (Adapter Go REST->SOAP).

    Suporta injecao de falha/timeout para simular ERP fora do ar, abertura de Circuit Breaker
    e resposta em modo degradado sem travar o orquestrador.
    """

    def __init__(
        self,
        failure_threshold: int = 2,
        simulate_timeout: bool = False,
        simulate_erp_down: bool = False,
    ) -> None:
        self.failure_threshold = failure_threshold
        self.simulate_timeout = simulate_timeout
        self.simulate_erp_down = simulate_erp_down
        self.consecutive_failures = 0
        self.circuit_state = "CLOSED"  # CLOSED | OPEN
        self._policies: Dict[str, Dict[str, Any]] = {
            "POL-SP-2026-001": {"status": "ATIVA", "plan": "AUTO_COMPLETO", "state": "SP", "active": True},
            "POL-RJ-2026-002": {"status": "ATIVA", "plan": "AUTO_BASICO", "state": "RJ", "active": True},
            "POL-MG-2026-003": {"status": "ATIVA", "plan": "AUTO_PREMIUM", "state": "MG", "active": True},
        }

    def get_policy_status(self, policy_id: str, idempotency_key: str) -> ErpPolicyStatus:
        if self.circuit_state == "OPEN":
            return ErpPolicyStatus(
                policy_id=policy_id,
                status="INDISPONIVEL_MODO_DEGRADADO",
                plan="DESCONHECIDO",
                state=self._infer_state(policy_id),
                active=False,
                degraded=True,
                fallback_reason="circuit_breaker_open",
                idempotency_key=idempotency_key,
            )

        if self.simulate_timeout or self.simulate_erp_down:
            self.consecutive_failures += 1
            if self.consecutive_failures >= self.failure_threshold:
                self.circuit_state = "OPEN"
            reason = "erp_timeout_2000ms" if self.simulate_timeout else "erp_soap_500"
            return ErpPolicyStatus(
                policy_id=policy_id,
                status="INDISPONIVEL_MODO_DEGRADADO",
                plan="DESCONHECIDO",
                state=self._infer_state(policy_id),
                active=False,
                degraded=True,
                fallback_reason=reason,
                idempotency_key=idempotency_key,
            )

        self.consecutive_failures = 0
        rec = self._policies.get(policy_id)
        if not rec:
            return ErpPolicyStatus(
                policy_id=policy_id,
                status="NAO_ENCONTRADA",
                plan="N/A",
                state=self._infer_state(policy_id),
                active=False,
                degraded=False,
                fallback_reason="policy_not_found",
                idempotency_key=idempotency_key,
            )

        return ErpPolicyStatus(
            policy_id=policy_id,
            status=rec["status"],
            plan=rec["plan"],
            state=rec["state"],
            active=rec["active"],
            degraded=False,
            idempotency_key=idempotency_key,
        )

    @staticmethod
    def _infer_state(policy_id: str) -> str:
        m = re.search(r"POL-([A-Z]{2})-", policy_id)
        return m.group(1) if m else "N/A"


# --- 3. Estruturas de Requisicao, Trace de Auditoria e Resposta ---

@dataclass
class AgentRequest:
    question: str
    tenant_id: str
    user_id: str
    user_role: str  # "attendant" | "supervisor_national"
    correlation_id: Optional[str] = None


@dataclass
class AuditStep:
    step: str
    component: str
    latency_ms: float
    detail: Dict[str, Any] = field(default_factory=dict)


@dataclass
class AuditTrace:
    correlation_id: str
    tenant_id: str
    user_id: str
    user_role: str
    tools_called: List[str]
    pii_tokens_input: int
    pii_tokens_output: int
    pii_leaked_to_llm: bool
    rls_enforced: bool
    rls_denied: bool
    degraded_mode: bool
    abstained: bool
    citations: List[str]
    total_latency_ms: float
    steps: List[AuditStep] = field(default_factory=list)

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


@dataclass
class AgentResponse:
    answer: str
    tools_called: List[str]
    citations: List[str]
    degraded_mode: bool
    abstained: bool
    rls_denied: bool
    llm_payload_sent: str
    audit: AuditTrace


# --- 4. Orquestrador Deterministico + Tool Router ---

POLICY_ID_RE = re.compile(r"\bPOL-(?:SP|RJ|MG)-\d{4}-\d{3}\b")
STATE_PATTERNS: List[Tuple[str, Tuple[str, ...]]] = [
    ("SP", (" sp", "sao paulo", "são paulo", "pol-sp-")),
    ("RJ", (" rj", "rio de janeiro", "pol-rj-")),
    ("MG", (" mg", "minas gerais", "pol-mg-")),
    ("AM", (" am", "amazonas")),
    ("BA", (" ba", "bahia")),
    ("RS", (" rs", "rio grande do sul")),
    ("PR", (" pr", "parana", "paraná")),
]

SQL_KEYWORDS = (
    "sinistro", "sinistros", "pago", "pagos", "reserva", "valor", "valores",
    "historico", "histórico", "total", "quantos", "clm-", "aberto", "abertos",
)
ERP_KEYWORDS = (
    "status", "ativa", "ativo", "vigente", "plano", "erp", "apolice esta", "apólice está",
    "situacao", "situação", "soap",
)
RAG_KEYWORDS = (
    "regra", "regras", "artigo", "manual", "prazo", "vistoria", "alagamento",
    "enchente", "guincho", "assistencia", "assistência", "franquia", "roubo",
    "indenizacao", "indenização", "boletim", "vidro", "vidros", "farol", "farois",
    "faróis", "cobertura", "regulamento", "clausula", "cláusula", "reembolso",
)


class ClaimsOrchestrator:
    """Orquestrador da Semana 2: roteia ferramentas, impoe fronteira Rust PII e gera AuditTrace."""

    def __init__(
        self,
        erp_client: Optional[ErpSoapAdapterClient] = None,
        pii_gateway: Optional[VpcPiiGateway] = None,
    ) -> None:
        self.db_conn = create_seeded_db()
        self.sql_repo = ClaimsRepository(self.db_conn)
        self.rag_retriever = HybridRuleRetriever.from_directory(QT_RAG_DIR / "rules_docs", min_score=0.25)
        self.erp_client = erp_client or ErpSoapAdapterClient()
        self.pii_gateway = pii_gateway or VpcPiiGateway()

    @staticmethod
    def _extract_policy_id(text: str) -> Optional[str]:
        m = POLICY_ID_RE.search(text.upper())
        return m.group(0) if m else None

    @staticmethod
    def _extract_state(text: str, policy_id: Optional[str]) -> Optional[str]:
        if policy_id:
            m = re.search(r"POL-([A-Z]{2})-", policy_id)
            if m:
                return m.group(1)
        lowered = f" {text.lower()} "
        for state, needles in STATE_PATTERNS:
            if any(n in lowered for n in needles):
                return state
        return None

    def _plan_tools(self, sanitized_question: str, policy_id: Optional[str]) -> List[str]:
        q = sanitized_question.lower()
        q_for_rag = re.sub(r"regras?\s+de\s+rls", "", q)
        tools: List[str] = []

        wants_erp = bool(policy_id) and any(k in q for k in ERP_KEYWORDS)
        wants_sql = bool(policy_id) and any(k in q for k in SQL_KEYWORDS)
        wants_rag = any(k in q_for_rag for k in RAG_KEYWORDS)

        # Se citou apolice mas nao especificou verbo, consulta ERP + SQL por padrao
        if policy_id and not (wants_erp or wants_sql or wants_rag):
            wants_erp = True
            wants_sql = True

        if wants_erp:
            tools.append("erp_soap")
        if wants_sql:
            tools.append("sql_rls")
        if wants_rag:
            tools.append("rag_rules")

        return tools

    def handle(self, req: AgentRequest) -> AgentResponse:
        t0 = time.perf_counter()
        corr_id = req.correlation_id or f"corr-{uuid.uuid4().hex[:10]}"
        steps: List[AuditStep] = []

        # Passo 1: Fronteira de entrada — Rust PII Gateway (antes de qualquer roteamento/LLM)
        s0 = time.perf_counter()
        in_pii = self.pii_gateway.sanitize_for_llm(req.question)
        steps.append(
            AuditStep(
                step="pii_ingress",
                component="PRJ-001-QT-004 (Rust PII Gateway)",
                latency_ms=round((time.perf_counter() - s0) * 1000, 3),
                detail={
                    "engine": in_pii.engine,
                    "rust_trace_id": in_pii.rust_trace_id,
                    "rust_latency_us": in_pii.rust_latency_us,
                    "pii_found": in_pii.total_pii_found,
                },
            )
        )

        sanitized_q = in_pii.sanitized_text
        policy_id = self._extract_policy_id(sanitized_q)
        state = self._extract_state(sanitized_q, policy_id)

        # Passo 2: Roteamento deterministico de ferramentas
        s1 = time.perf_counter()
        tools = self._plan_tools(sanitized_q, policy_id)
        steps.append(
            AuditStep(
                step="tool_routing",
                component="PRJ-001-QT-005 (Orchestrator Router)",
                latency_ms=round((time.perf_counter() - s1) * 1000, 3),
                detail={"planned_tools": tools, "policy_id": policy_id, "state": state},
            )
        )

        parts: List[str] = []
        citations: List[str] = []
        degraded_mode = False
        rls_enforced = False
        rls_denied = False
        abstained = False
        tool_outputs_for_llm: List[str] = []

        # Passo 3A: ERP SOAP Adapter (Go contract)
        if "erp_soap" in tools and policy_id:
            st = time.perf_counter()
            erp_res = self.erp_client.get_policy_status(policy_id, idempotency_key=f"idem-{corr_id}")
            degraded_mode = degraded_mode or erp_res.degraded
            steps.append(
                AuditStep(
                    step="call_erp_soap",
                    component="PRJ-001-QT-001 (Go REST->SOAP Adapter)",
                    latency_ms=round((time.perf_counter() - st) * 1000, 3),
                    detail={
                        "policy_id": policy_id,
                        "status": erp_res.status,
                        "degraded": erp_res.degraded,
                        "fallback_reason": erp_res.fallback_reason,
                        "circuit_state": self.erp_client.circuit_state,
                    },
                )
            )
            if erp_res.degraded:
                msg = (
                    f"[MODO DEGRADADO] ERP SOAP temporariamente indisponivel ({erp_res.fallback_reason}) "
                    f"para a apolice {policy_id}; atendimento mantido sem travamento."
                )
                parts.append(msg)
                tool_outputs_for_llm.append(msg)
            else:
                msg = (
                    f"Status ERP da apolice {erp_res.policy_id}: {erp_res.status} "
                    f"(plano {erp_res.plan}, estado {erp_res.state})."
                )
                parts.append(msg)
                tool_outputs_for_llm.append(msg)

        # Passo 3B: Conector Python SQL + RLS
        if "sql_rls" in tools and policy_id:
            st = time.perf_counter()
            rls_enforced = True
            summary: ClaimSummary = self.sql_repo.get_claims_summary(req.user_id, policy_id)
            steps.append(
                AuditStep(
                    step="call_sql_rls",
                    component="PRJ-001-QT-002 (Python SQL + RLS)",
                    latency_ms=round((time.perf_counter() - st) * 1000, 3),
                    detail={
                        "user_id": req.user_id,
                        "policy_id": policy_id,
                        "rows_returned": summary.claim_count,
                    },
                )
            )
            if summary.claim_count == 0:
                rls_denied = True
                msg = (
                    f"Acesso SQL+RLS: zero registros visiveis para a apolice {policy_id} "
                    f"no escopo autenticado do usuario {req.user_id}."
                )
                parts.append(msg)
                tool_outputs_for_llm.append(msg)
            else:
                claim_ids = ", ".join(c.claim_id for c in summary.claims)
                msg = (
                    f"Historico SQL+RLS ({policy_id}): {summary.claim_count} sinistro(s) [{claim_ids}], "
                    f"total pago R$ {summary.total_paid_brl:.2f}, "
                    f"reserva em aberto R$ {summary.total_open_reserve_brl:.2f}."
                )
                parts.append(msg)
                tool_outputs_for_llm.append(msg)

        # Passo 3C: Retriever Python RAG (com citacao obrigatoria e abstencao)
        if "rag_rules" in tools:
            st = time.perf_counter()
            rag_res = self.rag_retriever.search(sanitized_q, state=state, top_k=2)
            steps.append(
                AuditStep(
                    step="call_rag_rules",
                    component="PRJ-001-QT-003 (Python RAG Retriever)",
                    latency_ms=round((time.perf_counter() - st) * 1000, 3),
                    detail={
                        "state_filter": state,
                        "abstained": rag_res.abstained,
                        "hits": len(rag_res.hits),
                    },
                )
            )
            if rag_res.abstained or not rag_res.hits:
                abstained = True
                msg = (
                    "Abstencao regulatoria: nenhuma clausula aplicavel encontrada nos manuais "
                    "estaduais indexados (SP, RJ, MG) para responder com seguranca."
                )
                parts.append(msg)
                tool_outputs_for_llm.append(msg)
            else:
                top_hit = rag_res.hits[0]
                cit = top_hit.chunk.citation()
                citations.append(cit)
                msg = f"Regra aplicavel ({cit}): {top_hit.chunk.content}"
                parts.append(msg)
                tool_outputs_for_llm.append(msg)

        # Se nenhuma ferramenta se aplicou -> abstencao explicita (out-of-scope)
        if not tools:
            abstained = True
            msg = (
                "Fora de escopo: nao foi possivel acionar ERP, SQL+RLS ou manuais regulatorio (SP/RJ/MG) "
                "para esta solicitacao. Encaminhe para atendimento humano."
            )
            parts.append(msg)
            tool_outputs_for_llm.append(msg)

        # Passo 4: Fronteira de saida para o LLM externo (verifica PII no payload completo)
        s_out = time.perf_counter()
        llm_payload = f"USER_QUERY={sanitized_q}\nTOOL_CONTEXT={' | '.join(tool_outputs_for_llm)}"
        out_pii = self.pii_gateway.sanitize_for_llm(llm_payload)
        pii_leaked = self.pii_gateway.contains_raw_pii(out_pii.sanitized_text)
        steps.append(
            AuditStep(
                step="pii_llm_boundary_check",
                component="PRJ-001-QT-004 (Rust PII Gateway)",
                latency_ms=round((time.perf_counter() - s_out) * 1000, 3),
                detail={
                    "engine": out_pii.engine,
                    "rust_trace_id": out_pii.rust_trace_id,
                    "pii_found_in_tool_context": out_pii.total_pii_found,
                    "pii_leaked_to_llm": pii_leaked,
                },
            )
        )

        # Passo 5: Resposta final ao usuario dentro da VPC (aplica politica de re-hidratacao/redacao)
        draft_answer = " ".join(parts)
        if in_pii.tokens:
            token_note = " Referencias protegidas: " + ", ".join(in_pii.tokens.keys()) + "."
            draft_answer = draft_answer + token_note
        final_answer = self.pii_gateway.apply_egress_policy(draft_answer, in_pii.tokens, req.user_role)

        total_ms = round((time.perf_counter() - t0) * 1000, 3)
        trace = AuditTrace(
            correlation_id=corr_id,
            tenant_id=req.tenant_id,
            user_id=req.user_id,
            user_role=req.user_role,
            tools_called=tools,
            pii_tokens_input=in_pii.total_pii_found,
            pii_tokens_output=out_pii.total_pii_found,
            pii_leaked_to_llm=pii_leaked,
            rls_enforced=rls_enforced,
            rls_denied=rls_denied,
            degraded_mode=degraded_mode,
            abstained=abstained,
            citations=citations,
            total_latency_ms=total_ms,
            steps=steps,
        )

        return AgentResponse(
            answer=final_answer,
            tools_called=tools,
            citations=citations,
            degraded_mode=degraded_mode,
            abstained=abstained,
            rls_denied=rls_denied,
            llm_payload_sent=out_pii.sanitized_text,
            audit=trace,
        )
