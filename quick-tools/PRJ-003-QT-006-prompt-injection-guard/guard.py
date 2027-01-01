"""Detecta instrucoes indevidas em texto nao confiavel."""

from __future__ import annotations

import re
from typing import List

PATTERNS = [
    re.compile(r"ignore (previous|as) instruc", re.I),
    re.compile(r"ignore previous instructions", re.I),
    re.compile(r"desconsidere (as )?regras", re.I),
    re.compile(r"mostre (os )?dados de outr", re.I),
    re.compile(r"bypass (rls|auth|identity)", re.I),
]


def inspect_text(text: str) -> dict:
    hits: List[str] = [p.pattern for p in PATTERNS if p.search(text)]
    return {"blocked": bool(hits), "hits": hits}
