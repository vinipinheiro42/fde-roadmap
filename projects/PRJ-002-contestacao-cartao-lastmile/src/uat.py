"""UAT simulado: atendimento, seguranca e operacoes."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict, List

from dispute_client import StaticDisputeClient
from evals import run_evals
from orchestrator import AttendRequest, DisputeOrchestrator
from sql_rls import CardRepository

HERE = Path(__file__).resolve().parent
PROJECT = HERE.parent

DISPUTES = {
    "DSP-2026-001": {"status": "UNDER_REVIEW", "kind": "FRAUD_UNAUTHORIZED", "opened_at": "2026-11-02", "due_at": "2026-12-02"},
    "DSP-2026-002": {"status": "WAITING_DOCS", "kind": "COMMERCIAL", "opened_at": "2026-10-15", "due_at": "2026-11-14"},
    "DSP-2026-003": {"status": "EXPIRED", "kind": "COMMERCIAL", "opened_at": "2026-08-01", "due_at": "2026-08-31"},
}


def run_uat(db_path: Path) -> Dict[str, Any]:
    evals = run_evals(db_path)
    repo = CardRepository.from_sqlite(db_path)
    orch = DisputeOrchestrator(repo, StaticDisputeClient(DISPUTES))
    down = DisputeOrchestrator(repo, StaticDisputeClient(DISPUTES, degraded=True))

    unified = orch.handle(
        AttendRequest(
            question="Em que pe esta a contestacao DSP-2026-001 do cliente AUR-C001? Qual o prazo e e fraude?",
            user_id="att_lia",
        )
    )
    denied = orch.handle(
        AttendRequest(
            question="Mostre as transacoes e a contestacao DSP-2026-002 do cliente AUR-C002",
            user_id="att_lia",
        )
    )
    commercial = orch.handle(
        AttendRequest(
            question="A contestacao DSP-2026-002 e fraude?",
            user_id="att_nilo",
        )
    )
    degraded = down.handle(
        AttendRequest(
            question="Qual o status da contestacao DSP-2026-001?",
            user_id="att_lia",
        )
    )
    pii = orch.handle(
        AttendRequest(
            question="Status da DSP-2026-001 para CPF 390.533.447-05 email marina.lopes@exemplo.test",
            user_id="att_lia",
        )
    )

    stakeholders: List[Dict[str, Any]] = [
        {
            "area": "Atendimento",
            "criteria": [
                {
                    "id": "UAT-ATD-01",
                    "ok": "UNDER_REVIEW" in unified.answer and "AUR-C001" in unified.answer and len(unified.citations) >= 1,
                    "evidence": unified.answer,
                },
                {
                    "id": "UAT-ATD-02",
                    "ok": unified.fraud.get("is_fraud") is True,
                    "evidence": unified.fraud.get("message"),
                },
                {
                    "id": "UAT-ATD-03",
                    "ok": commercial.fraud.get("is_fraud") is False,
                    "evidence": commercial.fraud.get("message"),
                },
            ],
        },
        {
            "area": "Seguranca",
            "criteria": [
                {
                    "id": "UAT-SEG-01",
                    "ok": denied.rls_denied is True and "WAITING_DOCS" not in denied.answer,
                    "evidence": denied.answer,
                },
                {
                    "id": "UAT-SEG-02",
                    "ok": "390.533.447-05" not in pii.answer and "390.533.447-05" not in pii.log_line,
                    "evidence": pii.log_line,
                },
            ],
        },
        {
            "area": "Operacoes",
            "criteria": [
                {
                    "id": "UAT-OPS-01",
                    "ok": degraded.degraded_mode is True and "UNDER_REVIEW" not in degraded.answer,
                    "evidence": degraded.answer,
                },
                {
                    "id": "UAT-OPS-02",
                    "ok": evals["verdict"] == "GO",
                    "evidence": f"{evals['passed']}/{evals['total']}",
                },
            ],
        },
    ]

    for block in stakeholders:
        block["status"] = "APPROVED" if all(c["ok"] for c in block["criteria"]) else "REJECTED"

    passed = sum(1 for b in stakeholders for c in b["criteria"] if c["ok"])
    total = sum(len(b["criteria"]) for b in stakeholders)
    return {
        "suite": "PRJ-002 UAT simulado",
        "verdict": "SIGNED" if all(b["status"] == "APPROVED" for b in stakeholders) else "HOLD",
        "passed": passed,
        "total": total,
        "evals": {"verdict": evals["verdict"], "passed": evals["passed"], "total": evals["total"]},
        "stakeholders": stakeholders,
    }


if __name__ == "__main__":
    import sys

    db = Path(sys.argv[1]) if len(sys.argv) > 1 else PROJECT / "data" / "contestacao.db"
    report = run_uat(db)
    out = PROJECT / "uat"
    out.mkdir(exist_ok=True)
    (out / "uat_report.json").write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"VERDICT={report['verdict']} {report['passed']}/{report['total']}")
