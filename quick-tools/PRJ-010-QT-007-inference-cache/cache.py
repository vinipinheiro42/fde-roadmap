"""Cache de resposta e caminho curto para pergunta repetida."""

from __future__ import annotations


class ResponseCache:
    def __init__(self) -> None:
        self.store: dict[str, str] = {}
        self.hits = 0
        self.misses = 0

    def get_or_compute(self, key: str, compute) -> str:
        if key in self.store:
            self.hits += 1
            return self.store[key]
        self.misses += 1
        value = compute()
        self.store[key] = value
        return value
