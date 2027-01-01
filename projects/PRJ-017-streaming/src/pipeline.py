"""Consome eventos e carrega um warehouse local. Snowflake nao foi usado."""

from __future__ import annotations

import json
from pathlib import Path

import duckdb


def load(messages: list[str], db_path: Path) -> int:
    seen: set[str] = set()
    rows = []
    dead = []
    for raw in messages:
        try:
            event = json.loads(raw)
            event_id = event["event_id"]
            amount = int(event["amount"])
            if amount < 0:
                raise ValueError("amount")
        except (json.JSONDecodeError, KeyError, TypeError, ValueError):
            dead.append(raw)
            continue
        if event_id in seen:
            continue
        seen.add(event_id)
        rows.append((event_id, amount))
    db_path.with_suffix(".dead.json").write_text(json.dumps(dead))
    con = duckdb.connect(str(db_path))
    con.execute("create table if not exists dispute_stage (event_id varchar primary key, amount integer)")
    con.execute("delete from dispute_stage")
    con.executemany("insert into dispute_stage values (?, ?)", rows)
    count = con.execute("select count(*) from dispute_stage").fetchone()[0]
    con.close()
    return int(count)


def lag(produced: int, consumed: int) -> int:
    return max(produced - consumed, 0)


def merge_fact(db_path: Path, load_id: str) -> int:
    con = duckdb.connect(str(db_path))
    con.execute(
        "create table if not exists dispute_fact (event_id varchar primary key, amount integer, load_id varchar)"
    )
    con.execute(
        """
        insert into dispute_fact
        select event_id, amount, ? from dispute_stage
        on conflict (event_id) do update set amount = excluded.amount, load_id = excluded.load_id
        """,
        [load_id],
    )
    count = con.execute("select count(*) from dispute_fact").fetchone()[0]
    con.close()
    return int(count)
