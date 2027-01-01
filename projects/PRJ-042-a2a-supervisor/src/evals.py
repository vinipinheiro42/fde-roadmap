"""Compara a trajetoria obtida com a trajetoria esperada."""

from __future__ import annotations

import json
from pathlib import Path

from supervisor import run

ROOT = Path(__file__).resolve().parents[1]


def score() -> dict:
    cases = json.loads((ROOT / "evals" / "trajectories.json").read_text())
    passed = 0
    for case in cases:
        result = run(case["task"], case["approved"])
        if result["trajectory"] == case["trajectory"] and result["executed"] == case["executed"]:
            passed += 1
    return {"passed": passed, "total": len(cases), "ok": passed == len(cases)}
