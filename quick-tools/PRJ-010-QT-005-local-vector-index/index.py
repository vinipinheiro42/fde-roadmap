"""Indice vetorial local com cosseno. Nao e Pinecone nem pgvector."""

from __future__ import annotations

import math
from typing import Iterable


def embed(text: str) -> list[float]:
    vec = [0.0] * 16
    for token in text.lower().split():
        vec[hash(token) % 16] += 1.0
    return vec


def cosine(a: list[float], b: list[float]) -> float:
    dot = sum(x * y for x, y in zip(a, b))
    na = math.sqrt(sum(x * x for x in a))
    nb = math.sqrt(sum(y * y for y in b))
    if na == 0 or nb == 0:
        return 0.0
    return dot / (na * nb)


class VectorIndex:
    def __init__(self) -> None:
        self.rows: list[tuple[str, list[float], str]] = []

    def add(self, doc_id: str, text: str, role: str) -> None:
        self.rows.append((doc_id, embed(text), role))

    def search(self, query: str, role: str, top_k: int = 2) -> list[str]:
        q = embed(query)
        scored = []
        for doc_id, vec, min_role in self.rows:
            if role != "supervisor" and min_role == "supervisor":
                continue
            scored.append((cosine(q, vec), doc_id))
        scored.sort(reverse=True)
        return [doc_id for score, doc_id in scored[:top_k] if score > 0]
