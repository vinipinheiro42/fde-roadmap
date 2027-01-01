"""Consulta de transacoes e contestacoes com RLS por carteira do atendente.

O escopo vem da tabela attendants, nunca do chamador. SQLite no laboratorio;
o mesmo filtro vale como defesa em profundidade se o banco for Postgres.
"""

from __future__ import annotations

import sqlite3
from dataclasses import dataclass
from decimal import Decimal
from pathlib import Path
from typing import List, Optional


@dataclass(frozen=True)
class AttendantContext:
    user_id: str
    role: str
    portfolio_scope: str


@dataclass(frozen=True)
class TransactionRecord:
    txn_id: str
    customer_id: str
    merchant: str
    amount_brl: Decimal
    posted_at: str
    portfolio_id: str


@dataclass(frozen=True)
class DisputeRecord:
    dispute_id: str
    txn_id: str
    customer_id: str
    status: str
    reason_code: str
    kind: str
    opened_at: str
    due_at: str
    portfolio_id: str


class CardRepository:
    def __init__(self, conn: sqlite3.Connection) -> None:
        self.conn = conn
        self.conn.row_factory = sqlite3.Row

    @classmethod
    def from_sqlite(cls, path: Path) -> "CardRepository":
        conn = sqlite3.connect(path, check_same_thread=False)
        conn.row_factory = sqlite3.Row
        return cls(conn)

    def resolve_attendant(self, user_id: str) -> AttendantContext:
        row = self.conn.execute(
            "SELECT user_id, role, portfolio_scope FROM attendants WHERE user_id = ?",
            (user_id,),
        ).fetchone()
        if row is None:
            raise PermissionError(f"atendente sem escopo: {user_id}")
        return AttendantContext(row["user_id"], row["role"], row["portfolio_scope"])

    def _portfolio_clause(self, ctx: AttendantContext) -> tuple[str, tuple]:
        if ctx.role == "supervisor" and ctx.portfolio_scope == "ALL":
            return "", ()
        return " AND portfolio_id = ?", (ctx.portfolio_scope,)

    def list_transactions(self, user_id: str, customer_id: str) -> List[TransactionRecord]:
        ctx = self.resolve_attendant(user_id)
        extra, params = self._portfolio_clause(ctx)
        rows = self.conn.execute(
            f"""
            SELECT txn_id, customer_id, merchant, amount_brl, posted_at, portfolio_id
            FROM transactions
            WHERE customer_id = ?{extra}
            ORDER BY posted_at ASC
            """,
            (customer_id, *params),
        ).fetchall()
        return [
            TransactionRecord(
                txn_id=r["txn_id"],
                customer_id=r["customer_id"],
                merchant=r["merchant"],
                amount_brl=Decimal(r["amount_brl"]),
                posted_at=r["posted_at"],
                portfolio_id=r["portfolio_id"],
            )
            for r in rows
        ]

    def get_dispute(self, user_id: str, dispute_id: str) -> Optional[DisputeRecord]:
        ctx = self.resolve_attendant(user_id)
        extra, params = self._portfolio_clause(ctx)
        row = self.conn.execute(
            f"""
            SELECT dispute_id, txn_id, customer_id, status, reason_code, kind,
                   opened_at, due_at, portfolio_id
            FROM disputes
            WHERE dispute_id = ?{extra}
            """,
            (dispute_id, *params),
        ).fetchone()
        if row is None:
            return None
        return DisputeRecord(
            dispute_id=row["dispute_id"],
            txn_id=row["txn_id"],
            customer_id=row["customer_id"],
            status=row["status"],
            reason_code=row["reason_code"],
            kind=row["kind"],
            opened_at=row["opened_at"],
            due_at=row["due_at"],
            portfolio_id=row["portfolio_id"],
        )

    def find_dispute_for_customer(self, user_id: str, customer_id: str) -> Optional[DisputeRecord]:
        ctx = self.resolve_attendant(user_id)
        extra, params = self._portfolio_clause(ctx)
        row = self.conn.execute(
            f"""
            SELECT dispute_id, txn_id, customer_id, status, reason_code, kind,
                   opened_at, due_at, portfolio_id
            FROM disputes
            WHERE customer_id = ?{extra}
            ORDER BY opened_at DESC
            LIMIT 1
            """,
            (customer_id, *params),
        ).fetchone()
        if row is None:
            return None
        return DisputeRecord(
            dispute_id=row["dispute_id"],
            txn_id=row["txn_id"],
            customer_id=row["customer_id"],
            status=row["status"],
            reason_code=row["reason_code"],
            kind=row["kind"],
            opened_at=row["opened_at"],
            due_at=row["due_at"],
            portfolio_id=row["portfolio_id"],
        )
