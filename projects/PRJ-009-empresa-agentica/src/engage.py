"""Coordenador chama dois agentes A2A e so segue com aprovacao humana."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3] / "quick-tools"
sys.path.insert(0, str(ROOT / "PRJ-009-QT-001-a2a-local"))
sys.path.insert(0, str(ROOT / "PRJ-009-QT-003-multi-client-config"))
sys.path.insert(0, str(ROOT / "PRJ-003-QT-007-human-approval-audit"))

from a2a import send_task  # noqa: E402
from approval import ApprovalLedger  # noqa: E402
from config import load  # noqa: E402


def run(client_id: str, customer_id: str) -> dict:
    cfg = load(client_id)
    attend = send_task("attend", {"task_id": "t-attend", "customer_id": customer_id})
    artifacts = [attend["artifact"]]
    if "collect" in cfg["agents"]:
        artifacts.append(send_task("collect", {"task_id": "t-collect", "customer_id": customer_id})["artifact"])
    ledger = ApprovalLedger()
    ledger.propose({"proposal_id": "eng-1", "client_id": client_id})
    return {"client": cfg, "artifacts": artifacts, "approved": False, "chain_ok": ledger.verify_chain()}
