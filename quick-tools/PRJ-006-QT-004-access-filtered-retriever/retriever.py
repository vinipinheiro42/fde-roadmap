"""Busca textual com filtro de papel antes de devolver trecho."""

from __future__ import annotations

DOCS = [
    {"id": "d1", "text": "Marina Lopes comprou no ecommerce", "min_role": "attendant"},
    {"id": "d2", "text": "telefone 11988881001 da Marina", "min_role": "supervisor"},
]

RANK = {"attendant": 1, "supervisor": 2}


def search(query: str, role: str) -> list[dict]:
    allowed = [d for d in DOCS if RANK[role] >= RANK[d["min_role"]]]
    q = query.lower()
    return [d for d in allowed if any(tok in d["text"].lower() for tok in q.split())]
