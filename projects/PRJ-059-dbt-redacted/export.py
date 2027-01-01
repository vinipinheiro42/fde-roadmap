"""Exporta do DynamoDB local as notas que ja passaram pelo redator."""

from __future__ import annotations

import csv
import os
from pathlib import Path

import boto3

OUT = Path(__file__).resolve().parent / "seeds" / "redacted_notes.csv"


def main() -> None:
    os.environ.setdefault("AWS_ACCESS_KEY_ID", "test")
    os.environ.setdefault("AWS_SECRET_ACCESS_KEY", "test")
    table = boto3.resource("dynamodb", endpoint_url="http://127.0.0.1:4566", region_name="us-east-1").Table("idempotency_keys")
    rows = []
    for item in table.scan().get("Items", []):
        note = item.get("note", "")
        if "[cartao]" in note and "4111" not in note:
            rows.append({"idempotency_key": item["idempotency_key"], "note": note})
    if not rows:
        raise SystemExit("no redacted notes")
    OUT.parent.mkdir(exist_ok=True)
    with OUT.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=["idempotency_key", "note"])
        writer.writeheader()
        writer.writerows(rows)
    print(f"exported {len(rows)}")


if __name__ == "__main__":
    main()
