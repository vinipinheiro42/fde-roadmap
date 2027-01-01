"""Failover local: promove a replica e restaura backup. RTO/RPO declarados no projeto."""

from __future__ import annotations

import json
from pathlib import Path


def replicate(primary: Path, replica: Path) -> None:
    replica.write_text(primary.read_text(encoding="utf-8"), encoding="utf-8")


def promote(replica: Path) -> dict:
    return json.loads(replica.read_text(encoding="utf-8"))


def restore(backup: Path, primary: Path) -> None:
    primary.write_text(backup.read_text(encoding="utf-8"), encoding="utf-8")
