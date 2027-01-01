"""Log local de eventos com entrega pelo menos uma vez e consumo idempotente.

Nao e Kafka. O laboratorio nao subiu Redpanda. O contrato e o mesmo: append,
leitura, duplicata e fila de erro.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Callable, Dict, List


class EventLog:
    def __init__(self, path: Path) -> None:
        self.path = path
        self.path.parent.mkdir(parents=True, exist_ok=True)
        if not self.path.exists():
            self.path.write_text("", encoding="utf-8")

    def append(self, event: dict) -> None:
        with self.path.open("a", encoding="utf-8") as fh:
            fh.write(json.dumps(event) + "\n")

    def read_all(self) -> List[dict]:
        rows = []
        for line in self.path.read_text(encoding="utf-8").splitlines():
            if line.strip():
                rows.append(json.loads(line))
        return rows


class IdempotentConsumer:
    def __init__(self) -> None:
        self.seen: set[str] = set()
        self.effects: List[dict] = []
        self.dlq: List[dict] = []

    def consume(self, events: List[dict], handler: Callable[[dict], None]) -> None:
        for event in events:
            event_id = event["event_id"]
            if event_id in self.seen:
                continue
            try:
                handler(event)
                self.seen.add(event_id)
                self.effects.append(event)
            except Exception as exc:  # noqa: BLE001
                self.dlq.append({"event": event, "error": str(exc)})
