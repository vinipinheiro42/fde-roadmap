"""Compara o provedor falso com o modelo local. Bedrock nao entra."""

from __future__ import annotations

import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "PRJ-012-QT-001-local-model"))
from generate import generate  # noqa: E402


def compare(prompt: str) -> dict:
    t0 = time.perf_counter()
    local = generate(prompt)
    local_ms = round((time.perf_counter() - t0) * 1000, 1)
    return {
        "fake": {"provider": "fake", "text": "Vou consultar a contestacao.", "ms": 0.0},
        "local": {"provider": local["model"], "text": local["text"], "ms": local_ms},
        "bedrock": "nao chamado",
    }
