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

    def enqueue(self, event_id: str, payload: str) -> str:
        items = json.loads(self.path.read_text())
        for item in items:
            if item["event_id"] == event_id:
                if item["payload"] != payload:
                    item["conflict"] = True
                    self.path.write_text(json.dumps(items))
                    return "conflict"
                return "duplicate"
        items.append({"event_id": event_id, "payload": payload, "synced": False, "attempts": 0})
        self.path.write_text(json.dumps(items))
        return "queued"

    def sync(self, online: bool) -> list[str]:
        if not online:
            return []
        items = json.loads(self.path.read_text())
        sent = []
        for item in items:
            if item.get("conflict"):
                continue
            if not item["synced"]:
                item["attempts"] = item.get("attempts", 0) + 1
                item["synced"] = True
                sent.append(item["event_id"])
        self.path.write_text(json.dumps(items))
        return sent
