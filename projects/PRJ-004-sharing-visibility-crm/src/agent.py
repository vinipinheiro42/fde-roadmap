"""Agente que consulta o CRM no contexto do usuario ou como servico."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3] / "quick-tools"
sys.path.insert(0, str(ROOT / "PRJ-004-QT-001-sharing-visibility"))
import sharing  # noqa: E402


def ask(user_id: str, customer_id: str, mode: str = "user_context") -> dict:
    conn = sharing.connect()
    rec = sharing.get_customer(conn, user_id, customer_id, mode=mode)
    conn.close()
    if rec is None:
        return {"ok": False, "answer": "Sem acesso a este cliente no contexto de execucao."}
    return {"ok": True, "answer": rec, "mode": mode}
