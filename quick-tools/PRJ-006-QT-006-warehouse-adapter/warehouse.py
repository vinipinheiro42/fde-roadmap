"""Consulta o mesmo perfil em DuckDB local. Snowflake nao foi usado."""

from __future__ import annotations

import duckdb


def load_profiles(profiles: list[dict]):
    conn = duckdb.connect(":memory:")
    conn.execute("CREATE TABLE profiles (profile_id VARCHAR, full_name VARCHAR, record_count INTEGER)")
    conn.executemany(
        "INSERT INTO profiles VALUES (?, ?, ?)",
        [(p["profile_id"], p["full_name"], p["record_count"]) for p in profiles],
    )
    return conn


def count_profiles(conn) -> int:
    return conn.execute("SELECT count(*) FROM profiles").fetchone()[0]
