"""Grava o trace de um turno e reproduz a mesma sequencia de passos."""

from __future__ import annotations

import json
from pathlib import Path


def save_trace(path: Path, steps: list[str]) -> None:
    path.write_text(json.dumps({"steps": steps}), encoding="utf-8")


def replay(path: Path) -> list[str]:
    return json.loads(path.read_text(encoding="utf-8"))["steps"]
