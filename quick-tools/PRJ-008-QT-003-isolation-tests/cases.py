"""Tentativas de leitura cruzada entre tenants."""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "PRJ-008-QT-001-tenant-context"))
from tenant import read_logical  # noqa: E402


def cross_read(actor_tenant: str, target_tenant: str) -> bool:
    rows = read_logical(actor_tenant)
    leaked = [row for row in read_logical(target_tenant) if row in rows]
    return bool(leaked)
