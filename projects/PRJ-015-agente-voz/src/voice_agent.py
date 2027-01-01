"""Agente de voz de laboratorio. O texto entra depois do STT."""

from __future__ import annotations

import re
import time

CARD = re.compile(r"\b(?:\d[ -]*?){13,19}\b")


def redact(text: str) -> str:
    return CARD.sub("[cartao]", text)


def intent(text: str) -> str:
    lowered = text.lower()
    if "contest" in lowered:
        return "contestacao"
    if "saldo" in lowered:
        return "saldo"
    return "humano"


def turn(text: str, speaking: bool) -> dict:
    if speaking and text.strip():
        return {"action": "barge_in", "reply": reply(text)}
    if not text.strip():
        return {"action": "silence", "reply": None}
    return {"action": "listen", "reply": reply(text)}


def reply(text: str) -> dict:
    started = time.perf_counter()
    safe = redact(text)
    kind = intent(safe)
    if kind == "contestacao":
        spoken = "Abri a contestacao. Um atendente confirma antes de enviar."
    elif kind == "saldo":
        spoken = "O saldo sintetico desta conta de laboratorio e 120 reais."
    else:
        spoken = "Vou transferir para um atendente."
    elapsed_ms = round((time.perf_counter() - started) * 1000, 3)
    return {
        "intent": kind,
        "transcript": safe,
        "reply": spoken,
        "latency_ms": elapsed_ms,
        "handoff": kind == "humano",
    }
