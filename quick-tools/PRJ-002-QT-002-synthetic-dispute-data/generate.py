"""Gera clientes, cartoes, transacoes e contestacoes com seed fixa.

Os identificadores sao ficticios. CPF, e-mail, telefone e cartao existem so
para exercitar a redacao de PII; nao correspondem a pessoas reais.
"""

from __future__ import annotations

import argparse
import csv
import json
import random
import sqlite3
from pathlib import Path
from typing import Any, Dict, List


SCHEMA_SQL = """
CREATE TABLE attendants (
    user_id TEXT PRIMARY KEY,
    role TEXT NOT NULL,
    portfolio_scope TEXT NOT NULL
);

CREATE TABLE customers (
    customer_id TEXT PRIMARY KEY,
    full_name TEXT NOT NULL,
    cpf TEXT NOT NULL,
    email TEXT NOT NULL,
    phone TEXT NOT NULL,
    portfolio_id TEXT NOT NULL
);

CREATE TABLE cards (
    card_id TEXT PRIMARY KEY,
    customer_id TEXT NOT NULL,
    pan_masked TEXT NOT NULL,
    status TEXT NOT NULL
);

CREATE TABLE transactions (
    txn_id TEXT PRIMARY KEY,
    customer_id TEXT NOT NULL,
    card_id TEXT NOT NULL,
    merchant TEXT NOT NULL,
    amount_brl TEXT NOT NULL,
    posted_at TEXT NOT NULL,
    portfolio_id TEXT NOT NULL
);

CREATE TABLE disputes (
    dispute_id TEXT PRIMARY KEY,
    txn_id TEXT NOT NULL,
    customer_id TEXT NOT NULL,
    status TEXT NOT NULL,
    reason_code TEXT NOT NULL,
    kind TEXT NOT NULL,
    opened_at TEXT NOT NULL,
    due_at TEXT NOT NULL,
    portfolio_id TEXT NOT NULL
);
"""


def build_dataset(seed: int = 42, client_id: str = "banco-aurora") -> Dict[str, List[Dict[str, Any]]]:
    rng = random.Random(seed)
    prefix = "AUR" if client_id == "banco-aurora" else "SER"

    attendants = [
        {"user_id": "att_lia", "role": "attendant", "portfolio_scope": "PORT-A"},
        {"user_id": "att_nilo", "role": "attendant", "portfolio_scope": "PORT-B"},
        {"user_id": "sup_vera", "role": "supervisor", "portfolio_scope": "ALL"},
    ]

    customers = [
        {
            "customer_id": f"{prefix}-C001",
            "full_name": "Marina Lopes",
            "cpf": "390.533.447-05",
            "email": "marina.lopes@exemplo.test",
            "phone": "(11) 98888-1001",
            "portfolio_id": "PORT-A",
        },
        {
            "customer_id": f"{prefix}-C002",
            "full_name": "Caio Ribeiro",
            "cpf": "153.509.460-56",
            "email": "caio.ribeiro@exemplo.test",
            "phone": "(21) 97777-2002",
            "portfolio_id": "PORT-B",
        },
        {
            "customer_id": f"{prefix}-C003",
            "full_name": "Helena Dias",
            "cpf": "111.444.777-35",
            "email": "helena.dias@exemplo.test",
            "phone": "(31) 96666-3003",
            "portfolio_id": "PORT-A",
        },
    ]

    cards = [
        {"card_id": f"{prefix}-K001", "customer_id": f"{prefix}-C001", "pan_masked": "4532********7766", "status": "ACTIVE"},
        {"card_id": f"{prefix}-K002", "customer_id": f"{prefix}-C002", "pan_masked": "5412********1122", "status": "ACTIVE"},
        {"card_id": f"{prefix}-K003", "customer_id": f"{prefix}-C003", "pan_masked": "4000********0002", "status": "BLOCKED"},
    ]

    merchants = ["Mercado Central", "Posto Norte", "Livraria Atlas", "Farmacia Bem"]
    transactions = []
    for idx, customer in enumerate(customers, start=1):
        for n in range(2):
            txn_id = f"{prefix}-T{idx}{n+1:02d}"
            transactions.append(
                {
                    "txn_id": txn_id,
                    "customer_id": customer["customer_id"],
                    "card_id": cards[idx - 1]["card_id"],
                    "merchant": merchants[(idx + n) % len(merchants)],
                    "amount_brl": f"{rng.randint(25, 890)}.{rng.randint(0, 99):02d}",
                    "posted_at": f"2026-1{n}-{(idx * 3) % 27 + 1:02d}",
                    "portfolio_id": customer["portfolio_id"],
                }
            )

    disputes = [
        {
            "dispute_id": "DSP-2026-001",
            "txn_id": f"{prefix}-T101",
            "customer_id": f"{prefix}-C001",
            "status": "UNDER_REVIEW",
            "reason_code": "UNAUTHORIZED",
            "kind": "FRAUD_UNAUTHORIZED",
            "opened_at": "2026-11-02",
            "due_at": "2026-12-02",
            "portfolio_id": "PORT-A",
        },
        {
            "dispute_id": "DSP-2026-002",
            "txn_id": f"{prefix}-T201",
            "customer_id": f"{prefix}-C002",
            "status": "WAITING_DOCS",
            "reason_code": "GOODS_NOT_RECEIVED",
            "kind": "COMMERCIAL",
            "opened_at": "2026-10-15",
            "due_at": "2026-11-14",
            "portfolio_id": "PORT-B",
        },
        {
            "dispute_id": "DSP-2026-003",
            "txn_id": f"{prefix}-T102",
            "customer_id": f"{prefix}-C001",
            "status": "EXPIRED",
            "reason_code": "DUPLICATE",
            "kind": "COMMERCIAL",
            "opened_at": "2026-08-01",
            "due_at": "2026-08-31",
            "portfolio_id": "PORT-A",
        },
    ]

    return {
        "attendants": attendants,
        "customers": customers,
        "cards": cards,
        "transactions": transactions,
        "disputes": disputes,
    }


def write_csv(path: Path, rows: List[Dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)


def write_sqlite(path: Path, dataset: Dict[str, List[Dict[str, Any]]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        path.unlink()
    conn = sqlite3.connect(path)
    conn.executescript(SCHEMA_SQL)
    for table, rows in dataset.items():
        cols = list(rows[0].keys())
        placeholders = ",".join("?" for _ in cols)
        conn.executemany(
            f"INSERT INTO {table} ({','.join(cols)}) VALUES ({placeholders})",
            [tuple(row[c] for c in cols) for row in rows],
        )
    conn.commit()
    conn.close()


def generate(out_dir: Path, seed: int = 42, client_id: str = "banco-aurora") -> Dict[str, List[Dict[str, Any]]]:
    dataset = build_dataset(seed=seed, client_id=client_id)
    out_dir.mkdir(parents=True, exist_ok=True)
    for name, rows in dataset.items():
        write_csv(out_dir / f"{name}.csv", rows)
    (out_dir / "disputes.json").write_text(json.dumps(dataset["disputes"], indent=2) + "\n", encoding="utf-8")
    write_sqlite(out_dir / "contestacao.db", dataset)
    return dataset


def main() -> None:
    parser = argparse.ArgumentParser(description="Gera massa sintetica de contestacao")
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--client", default="banco-aurora")
    args = parser.parse_args()
    generate(args.out, seed=args.seed, client_id=args.client)
    print(f"wrote synthetic data to {args.out}")


if __name__ == "__main__":
    main()
