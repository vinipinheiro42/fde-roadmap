"""Piloto: sombra, gate de regressao e criterio de expansao definido antes."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3] / "quick-tools"
for name in (
    "PRJ-007-QT-001-eval-regression",
    "PRJ-007-QT-003-shadow-mode",
    "PRJ-007-QT-006-experiment-analysis",
):
    sys.path.insert(0, str(ROOT / name))

from experiment import frequentist  # noqa: E402
from regress import compare  # noqa: E402
from shadow import compare as shadow_compare  # noqa: E402

EXPANSION_GATE = 0.70


def decide(baseline_rate: float, candidate_rate: float, shadow_matches: int, shadow_total: int) -> dict:
    gate = compare({"pass_rate": baseline_rate}, {"pass_rate": candidate_rate})
    agreement = shadow_matches / shadow_total
    expand = gate["gate"] == "GO" and agreement >= EXPANSION_GATE
    return {
        "eval_gate": gate["gate"],
        "shadow_agreement": round(agreement, 4),
        "expand": expand,
        "shadow": shadow_compare("ok", "ok"),
        "experiment": frequentist(60, 100, int(agreement * 100), 100),
    }
