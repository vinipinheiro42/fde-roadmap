"""Cota por tenant contra vizinho barulhento."""

from __future__ import annotations

from collections import defaultdict


class Quota:
    def __init__(self, limit: int) -> None:
        self.limit = limit
        self.used = defaultdict(int)

    def allow(self, tenant_id: str) -> bool:
        if self.used[tenant_id] >= self.limit:
            return False
        self.used[tenant_id] += 1
        return True
