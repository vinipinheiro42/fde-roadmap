"""Isolamento logico por tenant e isolamento fisico para tenant regulado."""

from __future__ import annotations

import json
from pathlib import Path

LOGICAL = {
    "bank-a": [{"id": "1", "note": "caso A"}],
    "bank-b": [{"id": "2", "note": "caso B"}],
}


def read_logical(tenant_id: str) -> list[dict]:
    return list(LOGICAL.get(tenant_id, []))


def read_physical(base: Path, tenant_id: str) -> list[dict]:
    path = base / f"{tenant_id}.json"
    if not path.exists():
        return []
    return json.loads(path.read_text(encoding="utf-8"))


def write_physical(base: Path, tenant_id: str, rows: list[dict]) -> None:
    base.mkdir(parents=True, exist_ok=True)
    (base / f"{tenant_id}.json").write_text(json.dumps(rows), encoding="utf-8")
