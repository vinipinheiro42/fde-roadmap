"""Fecha lacunas FDDS com dados sinteticos: Pandas, Polars, desenho e impacto."""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd
import polars as pl

ROOT = Path(__file__).resolve().parents[1]


def frames() -> tuple[pd.DataFrame, pl.DataFrame]:
    rng = np.random.default_rng(8)
    pdf = pd.DataFrame({
        "source": ["crm", "crm", "core", "core", "app", "app"],
        "amount": rng.normal(100, 10, 6).round(2),
    })
    return pdf, pl.from_pandas(pdf)


def pandas_polars() -> dict:
    pdf, pldf = frames()
    pandas_mean = float(pdf["amount"].mean())
    polars_mean = float(pldf["amount"].mean())
    return {"pandas_mean": round(pandas_mean, 3), "polars_mean": round(polars_mean, 3), "match": abs(pandas_mean - polars_mean) < 1e-9}


def sources() -> list[dict]:
    rows = [
        {"source": "core", "value": 5, "effort": 2, "viability": 5},
        {"source": "crm", "value": 4, "effort": 3, "viability": 4},
        {"source": "app", "value": 3, "effort": 4, "viability": 2},
    ]
    for row in rows:
        row["score"] = row["value"] + row["viability"] - row["effort"]
    return sorted(rows, key=lambda row: row["score"], reverse=True)


def stats() -> dict:
    rng = np.random.default_rng(8)
    sample = rng.normal(0, 1, 500)
    return {"mean": round(float(sample.mean()), 3), "variance": round(float(sample.var(ddof=1)), 3), "n": 500}


def interference() -> dict:
    rng = np.random.default_rng(8)
    clusters = np.repeat(np.arange(20), 10)
    treated_cluster = clusters < 10
    spillover = np.where(treated_cluster, 1.0, 0.0)
    y = 5 + spillover + rng.normal(0, 0.2, len(clusters))
    naive = float(y[treated_cluster].mean() - y[~treated_cluster].mean())
    return {"unit": "cluster", "clusters": 20, "effect": round(naive, 3)}


def multivariate() -> dict:
    rng = np.random.default_rng(8)
    rows = []
    for a in (0, 1):
        for b in (0, 1):
            y = rng.normal(10 + 1.2 * a + 0.8 * b + 0.5 * a * b, 1.0, 80)
            rows.append({"a": a, "b": b, "mean": round(float(y.mean()), 3)})
    return {"cells": rows}


def impact() -> dict:
    rng = np.random.default_rng(8)
    before = rng.normal(100, 8, 200)
    after = rng.normal(108, 8, 200)
    lift = float(after.mean() - before.mean())
    value = lift * 200
    cost = 400
    return {"lift": round(lift, 3), "value": round(value, 3), "cost": cost, "roi": round((value - cost) / cost, 3)}


def run() -> dict:
    report = {
        "frames": pandas_polars(),
        "sources": sources(),
        "stats": stats(),
        "interference": interference(),
        "multivariate": multivariate(),
        "impact": impact(),
    }
    (ROOT / "docs").mkdir(exist_ok=True)
    (ROOT / "docs" / "metrics.json").write_text(json.dumps(report, indent=2) + "\n")
    return report


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
