"""Classifica a fala ja transcrita."""

from __future__ import annotations


def intent(text: str) -> str:
    lowered = text.lower()
    if "contest" in lowered:
        return "contestacao"
    if "saldo" in lowered:
        return "saldo"
    return "humano"
