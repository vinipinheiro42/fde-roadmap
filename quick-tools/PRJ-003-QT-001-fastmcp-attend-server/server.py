"""Servidor FastMCP de atendimento. Ferramentas de leitura e proposta de escrita.

A abertura de contestacao so cria proposta. A execucao depende de aprovacao humana
na QT-007. Identidade e RLS continuam no codigo do projeto, nao no modelo.
"""

from __future__ import annotations

import sys
from pathlib import Path
from typing import Any, Dict

from fastmcp import FastMCP

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
P2_SRC = REPO / "projects" / "PRJ-002-contestacao-cartao-lastmile" / "src"
P2_GEN = REPO / "quick-tools" / "PRJ-002-QT-002-synthetic-dispute-data"

for path in (str(P2_SRC), str(P2_GEN)):
    if path not in sys.path:
        sys.path.insert(0, path)

from dispute_client import StaticDisputeClient  # noqa: E402
from fraud_check import classify_fraud  # noqa: E402
from sql_rls import CardRepository  # noqa: E402

DISPUTES = {
    "DSP-2026-001": {"status": "UNDER_REVIEW", "kind": "FRAUD_UNAUTHORIZED", "opened_at": "2026-11-02", "due_at": "2026-12-02"},
    "DSP-2026-002": {"status": "WAITING_DOCS", "kind": "COMMERCIAL", "opened_at": "2026-10-15", "due_at": "2026-11-14"},
    "DSP-2026-003": {"status": "EXPIRED", "kind": "COMMERCIAL", "opened_at": "2026-08-01", "due_at": "2026-08-31"},
}


def build_server(db_path: Path, proposals: Dict[str, dict] | None = None) -> FastMCP:
    repo = CardRepository.from_sqlite(db_path)
    client = StaticDisputeClient(DISPUTES)
    store = proposals if proposals is not None else {}
    mcp = FastMCP("prj-003-attend")

    @mcp.tool
    def get_dispute_status(user_id: str, dispute_id: str) -> Dict[str, Any]:
        row = repo.get_dispute(user_id, dispute_id)
        if row is None:
            return {"ok": False, "error": "rls_denied_or_missing"}
        live = client.get_status(dispute_id)
        return {
            "ok": True,
            "dispute_id": live.dispute_id,
            "status": live.status,
            "kind": live.kind,
            "customer_id": row.customer_id,
        }

    @mcp.tool
    def list_transactions(user_id: str, customer_id: str) -> Dict[str, Any]:
        rows = repo.list_transactions(user_id, customer_id)
        if not rows:
            return {"ok": False, "error": "rls_denied_or_empty", "transactions": []}
        return {
            "ok": True,
            "transactions": [
                {"txn_id": r.txn_id, "merchant": r.merchant, "amount_brl": str(r.amount_brl)}
                for r in rows
            ],
        }

    @mcp.tool
    def check_fraud(user_id: str, dispute_id: str) -> Dict[str, Any]:
        row = repo.get_dispute(user_id, dispute_id)
        if row is None:
            return {"ok": False, "error": "rls_denied_or_missing"}
        live = client.get_status(dispute_id)
        info = classify_fraud(live.kind)
        info["ok"] = True
        return info

    @mcp.tool
    def propose_open_dispute(user_id: str, customer_id: str, txn_id: str, reason: str) -> Dict[str, Any]:
        rows = repo.list_transactions(user_id, customer_id)
        if not any(r.txn_id == txn_id for r in rows):
            return {"ok": False, "error": "txn_not_visible"}
        proposal_id = f"PRP-{len(store)+1:03d}"
        store[proposal_id] = {
            "proposal_id": proposal_id,
            "user_id": user_id,
            "customer_id": customer_id,
            "txn_id": txn_id,
            "reason": reason,
            "status": "PENDING_APPROVAL",
        }
        return {"ok": True, "proposal": store[proposal_id], "executed": False}

    return mcp
