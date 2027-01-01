"""Compara duas rodadas de eval e bloqueia regressao."""

from __future__ import annotations


def compare(baseline: dict, candidate: dict) -> dict:
    dropped = candidate["pass_rate"] < baseline["pass_rate"]
    return {
        "baseline": baseline["pass_rate"],
        "candidate": candidate["pass_rate"],
        "regressed": dropped,
        "gate": "NO-GO" if dropped else "GO",
    }
