"""Entrada no formato de funcao. Nao roda em nuvem."""

from __future__ import annotations

import time

SEEN: dict[str, dict] = {}


def handler(event: dict, context: dict | None = None) -> dict:
    started = time.perf_counter()
    case_id = event.get("case_id")
    if not case_id:
        return {"statusCode": 400, "body": {"error": "case_id obrigatorio"}}
    key = event.get("idempotency_key") or case_id
    if key in SEEN:
        replay = dict(SEEN[key])
        replay["replayed"] = True
        return replay
    result = {
        "statusCode": 200,
        "body": {"case_id": case_id, "status": "recebida"},
        "cold_start_ms": round((time.perf_counter() - started) * 1000, 3),
        "runtime": "local",
        "replayed": False,
    }
    SEEN[key] = result
    return result
