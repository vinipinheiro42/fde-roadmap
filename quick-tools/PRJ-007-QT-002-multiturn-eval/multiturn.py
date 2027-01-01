"""Avalia conversa com varios turnos contra a sequencia esperada."""

from __future__ import annotations


def score(turns: list[dict]) -> dict:
    ok = all(t["got"] == t["expected"] for t in turns)
    return {"turns": len(turns), "passed": ok}
