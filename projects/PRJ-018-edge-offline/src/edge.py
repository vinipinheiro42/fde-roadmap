"""Fila local para o posto ficar offline e sincronizar depois."""

from __future__ import annotations

import json
from pathlib import Path


class EdgeQueue:
    def __init__(self, path: Path):
        self.path = path
        self.path.parent.mkdir(parents=True, exist_ok=True)
        if not self.path.exists():
            self.path.write_text("[]")

    def enqueue(self, event_id: str, payload: str) -> None:
        items = json.loads(self.path.read_text())
        if any(item["event_id"] == event_id for item in items):
            return
        items.append({"event_id": event_id, "payload": payload, "synced": False})
        self.path.write_text(json.dumps(items))

    def sync(self, online: bool) -> list[str]:
        if not online:
            return []
        items = json.loads(self.path.read_text())
        sent = []
        for item in items:
            if not item["synced"]:
                item["synced"] = True
                sent.append(item["event_id"])
        self.path.write_text(json.dumps(items))
        return sent
