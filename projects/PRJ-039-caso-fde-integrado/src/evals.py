"""Compara a tool com o status esperado. Sem modelo."""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def score(results: list[dict], cases_path: Path | None = None) -> dict:
    cases = json.loads((cases_path or ROOT / "evals" / "cases.json").read_text())
    by_id = {item["dispute_id"]: item["status"] for item in results}
    passed = sum(by_id.get(case["dispute_id"]) == case["status"] for case in cases)
    return {"passed": passed, "total": len(cases), "ok": passed == len(cases)}
