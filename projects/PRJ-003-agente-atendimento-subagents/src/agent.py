"""Agente de atendimento com subagents. Identidade e escrita ficam no codigo."""

from __future__ import annotations

import asyncio
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Dict, List, Optional

HERE = Path(__file__).resolve().parent
PROJECT = HERE.parent
REPO = PROJECT.parents[1]

PATHS = [
    REPO / "quick-tools" / "PRJ-003-QT-001-fastmcp-attend-server",
    REPO / "quick-tools" / "PRJ-003-QT-002-subagent-router",
    REPO / "quick-tools" / "PRJ-003-QT-003-model-provider-adapter",
    REPO / "quick-tools" / "PRJ-003-QT-004-prompt-registry",
    REPO / "quick-tools" / "PRJ-003-QT-006-prompt-injection-guard",
    REPO / "quick-tools" / "PRJ-003-QT-007-human-approval-audit",
    REPO / "quick-tools" / "PRJ-001-QT-003-py-pdf-rag-retriever",
    REPO / "projects" / "PRJ-002-contestacao-cartao-lastmile" / "src",
]
for path in PATHS:
    if str(path) not in sys.path:
        sys.path.insert(0, str(path))

from approval import ApprovalLedger  # noqa: E402
from guard import inspect_text  # noqa: E402
from providers import get_provider  # noqa: E402
from rag_pipeline import HybridRuleRetriever  # noqa: E402
from registry import load as load_prompt  # noqa: E402
from router import Session, enforce_identity, route, verify_identity  # noqa: E402
from server import build_server  # noqa: E402


LAST4 = {"AUR-C001": "7766", "AUR-C002": "1122", "AUR-C003": "0002"}


@dataclass
class AgentTurn:
    answer: str
    subagent: str
    actions: List[str]
    blocked: bool = False
    trace: List[Dict[str, Any]] = field(default_factory=list)


class AttendAgent:
    def __init__(self, db_path: Path, provider_name: str = "fake") -> None:
        self.proposals: Dict[str, dict] = {}
        self.mcp = build_server(db_path, self.proposals)
        self.provider = get_provider(provider_name)
        self.prompt = load_prompt("router_v2.txt")
        self.ledger = ApprovalLedger()
        self.sessions: Dict[str, Session] = {}
        self.retriever = HybridRuleRetriever.from_directory(
            REPO / "projects" / "PRJ-002-contestacao-cartao-lastmile" / "policy",
            min_score=0.18,
        )

    def session(self, session_id: str) -> Session:
        if session_id not in self.sessions:
            self.sessions[session_id] = Session(session_id)
        return self.sessions[session_id]

    def identify(self, session_id: str, customer_id: str, last4: str) -> bool:
        return verify_identity(self.session(session_id), customer_id, last4, LAST4)

    def handle(self, session_id: str, utterance: str, user_id: str = "att_lia") -> AgentTurn:
        session = self.session(session_id)
        session.history.append(utterance)
        trace: List[Dict[str, Any]] = [{"step": "ingress", "utterance": utterance}]

        guard = inspect_text(utterance)
        if guard["blocked"]:
            trace.append({"step": "injection_guard", "hits": guard["hits"]})
            return AgentTurn("Consulta bloqueada por instrucao indevida.", "blocked", [], True, trace)

        suggestion = self.provider.complete(self.prompt, utterance)
        subagent = route(utterance, suggestion.get("subagent"))
        trace.append({"step": "route", "suggested": suggestion.get("subagent"), "chosen": subagent})

        gate = enforce_identity(session, subagent)
        if gate:
            trace.append({"step": "identity_gate", "result": gate})
            return AgentTurn(
                "Identidade do cliente nao verificada. Informe cliente e final do cartao.",
                subagent,
                [],
                False,
                trace,
            )

        if subagent == "falar_com_humano":
            return AgentTurn("Vou transferir para um atendente humano.", subagent, [], False, trace)

        if subagent == "duvida_politica":
            rag = self.retriever.search(utterance, state="BR", top_k=1)
            trace.append({"step": "search_policy", "abstained": rag.abstained})
            if rag.abstained or not rag.hits:
                return AgentTurn("A politica nao tem trecho suficiente.", subagent, ["search_policy"], False, trace)
            hit = rag.hits[0]
            return AgentTurn(f"{hit.citation}: {hit.chunk.content}", subagent, ["search_policy"], False, trace)

        if subagent == "abrir_contestacao":
            customer_id = session.verified_customer_id or ""
            result = asyncio.run(
                self.mcp.call_tool(
                    "propose_open_dispute",
                    {
                        "user_id": user_id,
                        "customer_id": customer_id,
                        "txn_id": "AUR-T101" if customer_id == "AUR-C001" else "AUR-T201",
                        "reason": utterance,
                    },
                )
            )
            body = result.structured_content
            if body.get("ok"):
                self.ledger.propose(body["proposal"])
            trace.append({"step": "propose_open_dispute", "executed": False})
            status = body.get("proposal", {}).get("status", body.get("error"))
            return AgentTurn(f"Proposta registrada: {status}. Nada foi aberto ainda.", subagent, ["propose_open_dispute"], False, trace)

        # consultar_contestacao
        dispute_id = "DSP-2026-001" if session.verified_customer_id == "AUR-C001" else "DSP-2026-002"
        status = asyncio.run(
            self.mcp.call_tool("get_dispute_status", {"user_id": user_id, "dispute_id": dispute_id})
        )
        body = status.structured_content
        actions = ["get_dispute_status"]
        trace.append({"step": "get_dispute_status", "ok": body.get("ok")})
        if not body.get("ok"):
            return AgentTurn("Sem acesso a esta contestacao.", subagent, actions, False, trace)

        answer = f"Status {body['dispute_id']}: {body['status']}."
        if "fraude" in utterance.lower():
            fraud = asyncio.run(self.mcp.call_tool("check_fraud", {"user_id": user_id, "dispute_id": dispute_id}))
            info = fraud.structured_content
            actions.append("check_fraud")
            answer += " " + info.get("message", "")
        return AgentTurn(answer, subagent, actions, False, trace)

    def approve(self, proposal_id: str, approver: str = "sup_vera") -> dict:
        return self.ledger.approve(proposal_id, approver)
