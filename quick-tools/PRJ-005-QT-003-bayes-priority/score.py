"""Escore Beta-Binomial por lojista. Prior fraco quando ha pouca historia."""

from __future__ import annotations

from typing import Dict, Iterable


def beta_binomial_score(frauds: int, total: int, alpha: float = 1.0, beta: float = 8.0) -> float:
    if total < 0 or frauds < 0 or frauds > total:
        raise ValueError("contagens invalidas")
    return (frauds + alpha) / (total + alpha + beta)


def rank_merchants(events: Iterable[dict], alpha: float = 1.0, beta: float = 8.0) -> Dict[str, float]:
    stats: Dict[str, list[int]] = {}
    for event in events:
        merchant = event["merchant"]
        stats.setdefault(merchant, [0, 0])
        stats[merchant][1] += 1
        if event.get("label") == "fraud":
            stats[merchant][0] += 1
    return {m: round(beta_binomial_score(f, t, alpha, beta), 4) for m, (f, t) in stats.items()}
