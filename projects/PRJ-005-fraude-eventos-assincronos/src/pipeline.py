"""Triagem assincrona: evento, escore, dossie e aprovacao. Nada e bloqueado sozinho."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3] / "quick-tools"
for name in (
    "PRJ-005-QT-001-idempotent-event-log",
    "PRJ-005-QT-002-async-worker",
    "PRJ-005-QT-003-bayes-priority",
    "PRJ-005-QT-004-local-case-store",
    "PRJ-003-QT-007-human-approval-audit",
):
    sys.path.insert(0, str(ROOT / name))

from approval import ApprovalLedger  # noqa: E402
from eventlog import EventLog, IdempotentConsumer  # noqa: E402
from score import rank_merchants  # noqa: E402
from store import CaseStore  # noqa: E402
from worker import AsyncWorker  # noqa: E402


def run_triage(events_path: Path, cases_path: Path) -> dict:
    log = EventLog(events_path)
    consumer = IdempotentConsumer()
    consumer.consume(log.read_all(), lambda e: None)
    scores = rank_merchants(consumer.effects)
    store = CaseStore(cases_path)
    ledger = ApprovalLedger()
    worker = AsyncWorker()
    ranked = sorted(consumer.effects, key=lambda e: scores.get(e["merchant"], 0), reverse=True)
    dossiers = []
    for event in ranked:
        case_id = event["event_id"]
        dossier = {
            "case_id": case_id,
            "merchant": event["merchant"],
            "score": scores[event["merchant"]],
            "status": "PENDING_APPROVAL",
            "action": "prepare_dossier_only",
        }
        store.put(case_id, dossier)
        ledger.propose({"proposal_id": case_id, "case_id": case_id})
        worker.submit(case_id, dossier)
        worker.run(case_id, lambda _p: None)
        dossiers.append(dossier)
    return {"scores": scores, "dossiers": dossiers, "dlq": consumer.dlq, "chain_ok": ledger.verify_chain()}
