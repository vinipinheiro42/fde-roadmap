"""Consome eventos e carrega um warehouse local. Snowflake nao foi usado."""

from __future__ import annotations

import json
from pathlib import Path

import duckdb


def load(messages: list[str], db_path: Path) -> int:
    seen: set[str] = set()
    rows = []
    for raw in messages:
        event = json.loads(raw)
        event_id = event["event_id"]
        if event_id in seen:
            continue
        seen.add(event_id)
        rows.append((event_id, int(event["amount"])))
    con = duckdb.connect(str(db_path))
    con.execute("create table if not exists dispute_stage (event_id varchar primary key, amount integer)")
    con.execute("delete from dispute_stage")
    con.executemany("insert into dispute_stage values (?, ?)", rows)
    count = con.execute("select count(*) from dispute_stage").fetchone()[0]
    con.close()
    return int(count)
