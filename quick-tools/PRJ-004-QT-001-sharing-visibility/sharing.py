"""Modelo de sharing: papel, hierarquia, regra de carteira e campo.

Inspirado no recorte de visibilidade da Salesforce, implementado em Postgres.
O mascaramento de PII nao substitui este controle: quem executa e que limita o que aparece.
"""

from __future__ import annotations

import os
from typing import Any, Dict, List, Optional

import psycopg

ROLE_FIELDS = {
    "portfolio_manager": ["customer_id", "full_name", "portfolio_id", "email", "balance_brl", "overdue"],
    "partner_agent": ["customer_id", "full_name", "portfolio_id"],
    "collections": ["customer_id", "full_name", "balance_brl", "overdue"],
    "supervisor": ["customer_id", "full_name", "portfolio_id", "email", "cpf", "balance_brl", "overdue"],
    "service_agent": ["customer_id", "full_name"],
}


def dsn() -> str:
    return os.getenv("DATABASE_URL", "postgresql://fde:fde@127.0.0.1:5432/sharing")


def connect():
    return psycopg.connect(dsn())


def apply_schema(conn=None) -> None:
    close = False
    if conn is None:
        conn = connect()
        close = True
    sql = open(__file__.replace("sharing.py", "schema.sql"), encoding="utf-8").read()
    with conn.cursor() as cur:
        cur.execute(sql)
    conn.commit()
    if close:
        conn.close()


def load_user(conn, user_id: str) -> Dict[str, Any]:
    with conn.cursor() as cur:
        cur.execute(
            "SELECT user_id, role, portfolio_id, manager_id FROM app_users WHERE user_id = %s",
            (user_id,),
        )
        row = cur.fetchone()
    if not row:
        raise PermissionError(user_id)
    return {"user_id": row[0], "role": row[1], "portfolio_id": row[2], "manager_id": row[3]}


def visible_customers(conn, user_id: str, mode: str = "user_context") -> List[Dict[str, Any]]:
    actor = load_user(conn, "svc_agent" if mode == "service" else user_id)
    fields = ROLE_FIELDS[actor["role"]]
    with conn.cursor() as cur:
        cur.execute("SELECT set_config('app.role', %s, true)", (actor["role"],))
        cur.execute("SELECT set_config('app.portfolio', %s, true)", (actor["portfolio_id"],))
        if actor["role"] == "supervisor":
            cur.execute("SELECT customer_id, full_name, portfolio_id, owner_id, partner_visible, cpf, email, balance_brl, overdue FROM customers")
        elif actor["role"] == "portfolio_manager":
            cur.execute(
                "SELECT customer_id, full_name, portfolio_id, owner_id, partner_visible, cpf, email, balance_brl, overdue FROM customers WHERE portfolio_id = %s",
                (actor["portfolio_id"],),
            )
        elif actor["role"] == "partner_agent":
            cur.execute(
                "SELECT customer_id, full_name, portfolio_id, owner_id, partner_visible, cpf, email, balance_brl, overdue FROM customers WHERE partner_visible = TRUE"
            )
        elif actor["role"] == "collections":
            cur.execute(
                "SELECT customer_id, full_name, portfolio_id, owner_id, partner_visible, cpf, email, balance_brl, overdue FROM customers WHERE overdue = TRUE"
            )
        else:
            cur.execute(
                "SELECT customer_id, full_name, portfolio_id, owner_id, partner_visible, cpf, email, balance_brl, overdue FROM customers WHERE partner_visible = TRUE"
            )
        rows = cur.fetchall()
        cur.execute(
            "INSERT INTO audit_log (actor_id, action, detail) VALUES (%s, %s, %s)",
            (actor["user_id"], "list_customers", f"mode={mode};count={len(rows)}"),
        )
    conn.commit()
    keys = ["customer_id", "full_name", "portfolio_id", "owner_id", "partner_visible", "cpf", "email", "balance_brl", "overdue"]
    out = []
    for row in rows:
        rec = dict(zip(keys, row))
        out.append({k: rec[k] for k in fields})
    return out


def get_customer(conn, user_id: str, customer_id: str, mode: str = "user_context") -> Optional[Dict[str, Any]]:
    for rec in visible_customers(conn, user_id, mode=mode):
        if rec["customer_id"] == customer_id:
            return rec
    return None
