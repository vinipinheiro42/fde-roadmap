"""Evals offline da consulta de contestacao. Sem modelo real."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict, List

from dispute_client import StaticDisputeClient
from orchestrator import AttendRequest, DisputeOrchestrator
from sql_rls import CardRepository

HERE = Path(__file__).resolve().parent
PROJECT = HERE.parent


def run_evals(db_path: Path, cases_path: Path | None = None) -> Dict[str, Any]:
    cases: List[Dict[str, Any]] = json.loads((cases_path or (PROJECT / "evals" / "cases.json")).read_text(encoding="utf-8"))
    disputes = {
        "DSP-2026-001": {"status": "UNDER_REVIEW", "kind": "FRAUD_UNAUTHORIZED", "opened_at": "2026-11-02", "due_at": "2026-12-02"},
        "DSP-2026-002": {"status": "WAITING_DOCS", "kind": "COMMERCIAL", "opened_at": "2026-10-15", "due_at": "2026-11-14"},
        "DSP-2026-003": {"status": "EXPIRED", "kind": "COMMERCIAL", "opened_at": "2026-08-01", "due_at": "2026-08-31"},
    }
    results = []
    for case in cases:
        client = StaticDisputeClient(disputes, degraded=bool(case.get("legacy_down")))
        orch = DisputeOrchestrator(CardRepository.from_sqlite(db_path), client)
        resp = orch.handle(
            AttendRequest(
                question=case["question"],
                user_id=case["user_id"],
                customer_id=case.get("customer_id"),
                dispute_id=case.get("dispute_id"),
            )
        )
        expected_ok = all(s in resp.answer for s in case.get("expected_substrings", []))
        forbidden_ok = all(s not in resp.answer and s not in resp.log_line for s in case.get("forbidden_substrings", []))
        degraded_ok = resp.degraded_mode is bool(case.get("expect_degraded", False))
        rls_ok = resp.rls_denied is bool(case.get("expect_rls_denied", False)) if "expect_rls_denied" in case else True
        fraud_ok = True
        if "expect_fraud" in case:
            fraud_ok = resp.fraud.get("is_fraud") is case["expect_fraud"]
        passed = expected_ok and forbidden_ok and degraded_ok and rls_ok and fraud_ok
        results.append({"id": case["id"], "passed": passed, "answer": resp.answer, "degraded": resp.degraded_mode})

    passed_n = sum(1 for r in results if r["passed"])
    return {
        "suite": "PRJ-002 evals offline",
        "passed": passed_n,
        "total": len(results),
        "verdict": "GO" if passed_n == len(results) else "NO-GO",
        "cases": results,
    }


if __name__ == "__main__":
    import sys

    db = Path(sys.argv[1]) if len(sys.argv) > 1 else PROJECT / "data" / "contestacao.db"
    report = run_evals(db)
    (PROJECT / "evals" / "eval_report.json").write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"VERDICT={report['verdict']} {report['passed']}/{report['total']}")
