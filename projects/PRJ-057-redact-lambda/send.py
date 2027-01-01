"""Redige o cartao e grava o caso pela Lambda do LocalStack."""

from __future__ import annotations

import json
import os
import subprocess
from pathlib import Path

import boto3

BINARY = Path(__file__).resolve().parents[1] / "PRJ-049-rust-pii" / "target" / "release" / "prj049_pii"


def main() -> None:
    note = subprocess.run(
        [str(BINARY), "--stdin"],
        input="cartao 4111 1111 1111 1111",
        text=True,
        capture_output=True,
        check=True,
    ).stdout
    if "4111" in note or "[cartao]" not in note:
        raise SystemExit(note)
    os.environ.setdefault("AWS_ACCESS_KEY_ID", "test")
    os.environ.setdefault("AWS_SECRET_ACCESS_KEY", "test")
    key = "redact-" + os.urandom(3).hex()
    payload = {"idempotency_key": key, "case_id": "DSP-R", "note": note}
    lam = boto3.client("lambda", endpoint_url="http://127.0.0.1:4566", region_name="us-east-1")
    raw = lam.invoke(FunctionName="prj048-intake", Payload=json.dumps({"body": json.dumps(payload)}).encode())
    body = json.loads(json.loads(raw["Payload"].read())["body"])
    if body.get("replayed") is not False:
        raise SystemExit(body)
    table = boto3.resource("dynamodb", endpoint_url="http://127.0.0.1:4566", region_name="us-east-1").Table("idempotency_keys")
    item = table.get_item(Key={"idempotency_key": key}).get("Item")
    if not item or item.get("case_id") != "DSP-R" or "[cartao]" not in item.get("note", "") or "4111" in item.get("note", ""):
        raise SystemExit(item)
    print("redact_lambda_ok")


if __name__ == "__main__":
    main()
