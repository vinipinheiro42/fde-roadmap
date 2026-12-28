"""Parte A: Conector SQL parametrizado + Row-Level Security (RLS) — SEM RAG.

Dado estruturado (saldos, status, histórico de sinistros) nunca deve ir para RAG.
Aqui garantimos valores numéricos exatos e isolamento rigoroso por perfil/estado.
"""

from __future__ import annotations

import sqlite3
from dataclasses import dataclass
from decimal import Decimal
from typing import List


@dataclass(frozen=True)
class UserContext:
    user_id: str
    role: str          # "attendant" | "supervisor_national"
    region_scope: str  # "SP" | "RJ" | "MG" | "ALL"


@dataclass(frozen=True)
class ClaimRecord:
    claim_id: str
    policy_id: str
    region_state: str
    claim_type: str
    status: str
    paid_amount_brl: Decimal
    open_reserve_brl: Decimal
    opened_at: str


@dataclass(frozen=True)
class ClaimSummary:
    policy_id: str
    claim_count: int
    total_paid_brl: Decimal
    total_open_reserve_brl: Decimal
    claims: List[ClaimRecord]


SCHEMA_SQL = """
CREATE TABLE policies (
    policy_id TEXT PRIMARY KEY,
    holder_code TEXT NOT NULL,
    region_state TEXT NOT NULL,
    plan_name TEXT NOT NULL,
    deductible_brl TEXT NOT NULL
);

CREATE TABLE claims (
    claim_id TEXT PRIMARY KEY,
    policy_id TEXT NOT NULL REFERENCES policies(policy_id),
    region_state TEXT NOT NULL,
    claim_type TEXT NOT NULL,
    status TEXT NOT NULL,
    paid_amount_brl TEXT NOT NULL,
    open_reserve_brl TEXT NOT NULL,
    opened_at TEXT NOT NULL
);

CREATE TABLE user_scopes (
    user_id TEXT PRIMARY KEY,
    role TEXT NOT NULL,
    region_scope TEXT NOT NULL
);
"""


def create_seeded_db() -> sqlite3.Connection:
    conn = sqlite3.connect(":memory:")
    conn.row_factory = sqlite3.Row
    conn.executescript(SCHEMA_SQL)

    conn.executemany(
        "INSERT INTO user_scopes VALUES (?, ?, ?)",
        [
            ("usr_ana_sp", "attendant", "SP"),
            ("usr_bruno_rj", "attendant", "RJ"),
            ("usr_carla_sup", "supervisor_national", "ALL"),
        ],
    )

    conn.executemany(
        "INSERT INTO policies VALUES (?, ?, ?, ?, ?)",
        [
            ("POL-SP-2026-001", "CLI-9001", "SP", "AUTO_COMPLETO", "2500.00"),
            ("POL-RJ-2026-002", "CLI-9002", "RJ", "AUTO_BASICO", "3200.00"),
            ("POL-MG-2026-003", "CLI-9003", "MG", "AUTO_PREMIUM", "1800.00"),
        ],
    )

    conn.executemany(
        "INSERT INTO claims VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
        [
            ("CLM-SP-101", "POL-SP-2026-001", "SP", "ALAGAMENTO", "PAGO", "14250.50", "0.00", "2026-02-11"),
            ("CLM-SP-102", "POL-SP-2026-001", "SP", "COLISAO_PARCIAL", "EM_VISTORIA", "0.00", "6800.25", "2026-11-04"),
            ("CLM-RJ-201", "POL-RJ-2026-002", "RJ", "ROUBO_TOTAL", "EM_ANALISE", "0.00", "52000.00", "2026-10-19"),
            ("CLM-MG-301", "POL-MG-2026-003", "MG", "VIDROS", "PAGO", "980.00", "0.00", "2026-08-22"),
        ],
    )
    conn.commit()
    return conn


class ClaimsRepository:
    """Repositório determinístico com RLS aplicada em toda query."""

    def __init__(self, conn: sqlite3.Connection) -> None:
        self.conn = conn

    def _resolve_verified_scope(self, user_id: str) -> UserContext:
        row = self.conn.execute(
            "SELECT user_id, role, region_scope FROM user_scopes WHERE user_id = ?",
            (user_id,),
        ).fetchone()
        if row is None:
            raise PermissionError(f"Usuario sem escopo cadastrado: {user_id}")
        return UserContext(
            user_id=row["user_id"],
            role=row["role"],
            region_scope=row["region_scope"],
        )

    def get_claims_summary(self, user_id: str, policy_id: str) -> ClaimSummary:
        ctx = self._resolve_verified_scope(user_id)

        # Em Postgres real, usamos SET LOCAL app.region_scope + CREATE POLICY (RLS).
        # No conector last-mile, reforçamos o filtro com parâmetros bindados (zero SQL injection).
        if ctx.role == "supervisor_national" and ctx.region_scope == "ALL":
            rows = self.conn.execute(
                """
                SELECT claim_id, policy_id, region_state, claim_type, status,
                       paid_amount_brl, open_reserve_brl, opened_at
                FROM claims
                WHERE policy_id = ?
                ORDER BY opened_at ASC
                """,
                (policy_id,),
            ).fetchall()
        else:
            rows = self.conn.execute(
                """
                SELECT claim_id, policy_id, region_state, claim_type, status,
                       paid_amount_brl, open_reserve_brl, opened_at
                FROM claims
                WHERE policy_id = ? AND region_state = ?
                ORDER BY opened_at ASC
                """,
                (policy_id, ctx.region_scope),
            ).fetchall()

        claims = [
            ClaimRecord(
                claim_id=r["claim_id"],
                policy_id=r["policy_id"],
                region_state=r["region_state"],
                claim_type=r["claim_type"],
                status=r["status"],
                paid_amount_brl=Decimal(r["paid_amount_brl"]),
                open_reserve_brl=Decimal(r["open_reserve_brl"]),
                opened_at=r["opened_at"],
            )
            for r in rows
        ]

        total_paid = sum((c.paid_amount_brl for c in claims), Decimal("0.00"))
        total_reserve = sum((c.open_reserve_brl for c in claims), Decimal("0.00"))

        return ClaimSummary(
            policy_id=policy_id,
            claim_count=len(claims),
            total_paid_brl=total_paid,
            total_open_reserve_brl=total_reserve,
            claims=claims,
        )
