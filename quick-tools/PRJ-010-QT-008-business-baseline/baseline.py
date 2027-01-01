"""Baseline de atendimento com premissas explicitas. Nao e resultado de producao."""

from __future__ import annotations


def monthly_minutes(sessions: int, minutes_each: float, containment: float) -> dict:
    if not 0 <= containment <= 1:
        raise ValueError("containment")
    human = sessions * minutes_each
    avoided = human * containment
    return {
        "sessions": sessions,
        "human_minutes": human,
        "avoided_minutes_if_containment_holds": avoided,
        "premise": "containment e hipotese, nao medicao de producao",
    }
