"""Registro de prompts versionados em arquivo."""

from __future__ import annotations

from pathlib import Path

HERE = Path(__file__).resolve().parent
PROMPTS = HERE / "prompts"


def load(name: str) -> str:
    path = PROMPTS / name
    if not path.exists():
        raise FileNotFoundError(name)
    return path.read_text(encoding="utf-8")


def changelog() -> list[str]:
    return sorted(p.name for p in PROMPTS.glob("*.txt"))
