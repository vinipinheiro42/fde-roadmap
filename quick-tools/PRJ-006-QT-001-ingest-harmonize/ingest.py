"""Ingere quatro fontes sinteticas e harmoniza nomes de campo.

Modo copy grava bronze local. Modo federated so le, para representar Zero Copy.
"""

from __future__ import annotations

import csv
from pathlib import Path
from typing import Dict, List

SOURCES = {
    "ecommerce": [
        {"id": "E1", "nome": "Marina Lopes", "email": "marina.lopes@exemplo.test", "phone": "11988881001"},
        {"id": "E2", "nome": "Caio Ribeiro", "email": "caio.ribeiro@exemplo.test", "phone": "21977772002"},
    ],
    "loja": [
        {"id": "L1", "nome": "Marina L.", "email": "marina.lopes@exemplo.test", "phone": "11988881001"},
    ],
    "fidelidade": [
        {"id": "F1", "nome": "Marina Lopes", "email": "marina@exemplo.test", "phone": "11988881001"},
        {"id": "F2", "nome": "Helena Dias", "email": "helena.dias@exemplo.test", "phone": "31966663003"},
    ],
    "atendimento": [
        {"id": "A1", "nome": "Caio Ribeiro", "email": "caio.ribeiro@exemplo.test", "phone": "21977772002"},
    ],
}


def harmonize(source: str, row: dict) -> dict:
    return {
        "source": source,
        "source_id": row["id"],
        "full_name": row["nome"].strip(),
        "email": row["email"].lower(),
        "phone": "".join(ch for ch in row["phone"] if ch.isdigit()),
    }


def ingest(mode: str = "copy", out_dir: Path | None = None) -> List[dict]:
    rows: List[dict] = []
    for source, records in SOURCES.items():
        rows.extend(harmonize(source, rec) for rec in records)
    if mode == "copy" and out_dir is not None:
        out_dir.mkdir(parents=True, exist_ok=True)
        path = out_dir / "bronze.csv"
        with path.open("w", encoding="utf-8", newline="") as fh:
            writer = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
            writer.writeheader()
            writer.writerows(rows)
    return rows
