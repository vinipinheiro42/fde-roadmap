"""Qualidade, dicionario, safras e carga de streaming no DuckDB."""

from __future__ import annotations

import json
import subprocess
from pathlib import Path

import duckdb

ROOT = Path(__file__).resolve().parents[1]


def docker() -> list[str]:
    if subprocess.run(["docker", "info"], capture_output=True).returncode == 0:
        return ["docker"]
    return ["sudo", "docker"]


def run() -> dict:
    con = duckdb.connect()
    con.execute(f"create table contracts as select * from read_csv_auto('{(ROOT / 'data' / 'contracts.csv').as_posix()}')")
    quality = con.execute((ROOT / "sql" / "quality.sql").read_text()).fetchdf().to_dict(orient="records")[0]
    cohorts = con.execute((ROOT / "sql" / "cohorts.sql").read_text()).fetchdf().to_dict(orient="records")
    streamed = 0
    try:
        subprocess.run([*docker(), "exec", "redpanda", "rpk", "topic", "create", "warehouse-events", "-p", "1"], capture_output=True)
        subprocess.run(
            [*docker(), "exec", "-i", "redpanda", "rpk", "topic", "produce", "warehouse-events"],
            input='{"contract_id":"c7","amount":55}\n',
            text=True,
            capture_output=True,
            check=True,
        )
        consumed = subprocess.run(
            [*docker(), "exec", "redpanda", "rpk", "topic", "consume", "warehouse-events", "-n", "1", "-f", "%v"],
            text=True,
            capture_output=True,
            check=True,
        )
        event = json.loads(consumed.stdout.strip().splitlines()[0])
        con.execute("create table streamed(contract_id varchar, amount integer)")
        con.execute("insert into streamed values (?, ?)", [event["contract_id"], event["amount"]])
        streamed = con.execute("select count(*) from streamed").fetchone()[0]
    except Exception as exc:
        streamed = 0
        stream_error = str(exc)
    else:
        stream_error = ""
    report = {
        "rows": int(quality["rows"]),
        "missing_amount": int(quality["missing_amount"]),
        "completeness": round(1 - quality["missing_amount"] / quality["rows"], 3),
        "distinct_contracts": int(quality["distinct_contracts"]),
        "cohorts": cohorts,
        "streamed_rows": int(streamed),
        "stream_error": stream_error,
        "engine": "DuckDB",
        "snowflake": "nao usado",
    }
    (ROOT / "docs").mkdir(exist_ok=True)
    (ROOT / "docs" / "metrics.json").write_text(json.dumps(report, indent=2, default=str) + "\n")
    (ROOT / "docs" / "dictionary.md").write_text(
        "# Dicionario\n\n"
        "| Campo | Tipo | Descricao |\n"
        "| --- | --- | --- |\n"
        "| contract_id | texto | identificador sintetico |\n"
        "| cohort | texto | mes de origem |\n"
        "| months_observed | inteiro | meses ate o corte |\n"
        "| defaulted | inteiro | 1 se houve default observado |\n"
        "| amount | numero | valor; pode faltar |\n"
    )
    return report


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, default=str))
