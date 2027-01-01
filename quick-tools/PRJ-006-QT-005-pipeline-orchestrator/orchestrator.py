"""Orquestra ingestao, identidade e perfil em sequencia. Nao e Airflow."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
for name in (
    "PRJ-006-QT-001-ingest-harmonize",
    "PRJ-006-QT-002-identity-resolution",
    "PRJ-006-QT-003-unified-profile",
):
    sys.path.insert(0, str(ROOT / name))

from ingest import ingest  # noqa: E402
from profile import build_profiles  # noqa: E402
from resolve import quality, resolve  # noqa: E402


def run(mode: str = "federated") -> dict:
    rows = ingest(mode)
    groups = resolve(rows)
    profiles = build_profiles(groups)
    return {"rows": len(rows), "quality": quality(groups), "profiles": profiles}
