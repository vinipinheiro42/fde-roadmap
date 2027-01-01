"""Confere o contrato depois que Java e .NET gravaram."""

from __future__ import annotations

import json
from pathlib import Path

import psycopg

ROOT = Path(__file__).resolve().parents[1]


def main() -> None:
    contract = json.loads((ROOT / "contract.json").read_text())
    with psycopg.connect("postgresql://fde:fde@127.0.0.1:5432/sharing") as conn:
        for case in contract["cases"]:
            count = conn.execute(
                "select count(*) from connector_events where idempotency_key = %s",
                (case["key"],),
            ).fetchone()[0]
            if count != case["rows"]:
                raise SystemExit(f"{case['name']}: {count}")
    print("contract_ok")


if __name__ == "__main__":
    main()
