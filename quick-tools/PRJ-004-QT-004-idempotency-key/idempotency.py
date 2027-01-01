"""Guarda a primeira resposta de uma escrita e devolve a mesma nas repeticoes."""

from __future__ import annotations

import json
from typing import Any, Callable, Dict


def remember(conn, key: str, producer: Callable[[], Dict[str, Any]]) -> Dict[str, Any]:
    with conn.cursor() as cur:
        cur.execute("SELECT response_json FROM idempotency_keys WHERE idem_key = %s", (key,))
        row = cur.fetchone()
        if row:
            cached = json.loads(row[0])
            cached["replayed"] = True
            return cached
        payload = producer()
        payload["replayed"] = False
        cur.execute(
            "INSERT INTO idempotency_keys (idem_key, response_json) VALUES (%s, %s)",
            (key, json.dumps(payload)),
        )
        cur.execute(
            "INSERT INTO audit_log (actor_id, action, customer_id, detail) VALUES (%s, %s, %s, %s)",
            (payload.get("actor_id", "unknown"), "write", payload.get("customer_id"), key),
        )
    conn.commit()
    return payload
