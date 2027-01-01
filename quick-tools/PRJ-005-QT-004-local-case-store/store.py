"""Armazenamento de casos com esquema flexivel. Interface local; DynamoDB nao foi usado."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict, Optional


class CaseStore:
    def __init__(self, path: Path) -> None:
        self.path = path
        self.path.parent.mkdir(parents=True, exist_ok=True)
        if not self.path.exists():
            self.path.write_text("{}", encoding="utf-8")

    def _load(self) -> Dict[str, Any]:
        return json.loads(self.path.read_text(encoding="utf-8"))

    def put(self, case_id: str, payload: dict) -> None:
        data = self._load()
        data[case_id] = payload
        self.path.write_text(json.dumps(data, indent=2), encoding="utf-8")

    def get(self, case_id: str) -> Optional[dict]:
        return self._load().get(case_id)
