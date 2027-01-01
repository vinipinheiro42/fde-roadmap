"""Fila local com sincronizacao idempotente."""

from __future__ import annotations


class OfflineQueue:
    def __init__(self):
        self.items: dict[str, bool] = {}

    def enqueue(self, event_id: str) -> None:
        self.items.setdefault(event_id, False)

    def sync(self, online: bool) -> list[str]:
        if not online:
            return []
        sent = [key for key, synced in self.items.items() if not synced]
        for key in sent:
            self.items[key] = True
        return sent
