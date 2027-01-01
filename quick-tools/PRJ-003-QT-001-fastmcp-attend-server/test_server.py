import asyncio
import sys
from pathlib import Path

from server import build_server

REPO = Path(__file__).resolve().parents[2]
GEN = REPO / "quick-tools" / "PRJ-002-QT-002-synthetic-dispute-data"
sys.path.insert(0, str(GEN))
from generate import generate  # noqa: E402


def _call(mcp, name, args):
    return asyncio.run(mcp.call_tool(name, args))


def test_read_tools_and_write_is_proposal_only(tmp_path):
    generate(tmp_path, seed=42)
    proposals = {}
    mcp = build_server(tmp_path / "contestacao.db", proposals)

    status = _call(mcp, "get_dispute_status", {"user_id": "att_lia", "dispute_id": "DSP-2026-001"})
    assert status.structured_content["status"] == "UNDER_REVIEW"

    denied = _call(mcp, "list_transactions", {"user_id": "att_lia", "customer_id": "AUR-C002"})
    assert denied.structured_content["ok"] is False

    fraud = _call(mcp, "check_fraud", {"user_id": "att_lia", "dispute_id": "DSP-2026-001"})
    assert fraud.structured_content["is_fraud"] is True

    proposal = _call(
        mcp,
        "propose_open_dispute",
        {"user_id": "att_lia", "customer_id": "AUR-C001", "txn_id": "AUR-T101", "reason": "nao reconhece"},
    )
    body = proposal.structured_content
    assert body["executed"] is False
    assert body["proposal"]["status"] == "PENDING_APPROVAL"
    assert proposals
