"""APIs System, Process e Experience com JWT e chave de idempotencia."""

from __future__ import annotations

import sys
from pathlib import Path

from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel

ROOT = Path(__file__).resolve().parents[1]
for name in (
    "PRJ-004-QT-001-sharing-visibility",
    "PRJ-004-QT-003-customer-identity",
    "PRJ-004-QT-004-idempotency-key",
):
    sys.path.insert(0, str(ROOT / name))

import sharing  # noqa: E402
from idempotency import remember  # noqa: E402
from identity import read_token  # noqa: E402

app = FastAPI(title="PRJ-004 layered CRM", version="1.0.0")


class NoteIn(BaseModel):
    customer_id: str
    note: str


def _user(authorization: str | None) -> dict:
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(401, "missing_token")
    try:
        return read_token(authorization.split(" ", 1)[1])
    except Exception as exc:  # noqa: BLE001
        raise HTTPException(401, "invalid_token") from exc


@app.get("/system/customers/{customer_id}")
def system_get(customer_id: str, authorization: str | None = Header(default=None)):
    user = _user(authorization)
    conn = sharing.connect()
    rec = sharing.get_customer(conn, user["sub"], customer_id)
    conn.close()
    if rec is None:
        raise HTTPException(404, "not_visible")
    return rec


@app.post("/process/notes")
def process_note(
    body: NoteIn,
    authorization: str | None = Header(default=None),
    idempotency_key: str | None = Header(default=None, alias="Idempotency-Key"),
):
    user = _user(authorization)
    if not idempotency_key:
        raise HTTPException(400, "missing_idempotency_key")
    conn = sharing.connect()
    if sharing.get_customer(conn, user["sub"], body.customer_id) is None:
        conn.close()
        raise HTTPException(404, "not_visible")

    def produce():
        return {"actor_id": user["sub"], "customer_id": body.customer_id, "note": body.note, "stored": True}

    result = remember(conn, idempotency_key, produce)
    conn.close()
    return result


@app.get("/experience/customers/{customer_id}")
def experience_get(customer_id: str, authorization: str | None = Header(default=None)):
    rec = system_get(customer_id, authorization)
    return {"screen": "crm-resumo", "customer": rec}
