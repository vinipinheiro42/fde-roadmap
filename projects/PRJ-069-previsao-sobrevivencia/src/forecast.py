"""Previsao para decisao, intervalo calibrado e sobrevivencia sintetica."""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np
from sklearn.linear_model import QuantileRegressor, Ridge

ROOT = Path(__file__).resolve().parents[1]


def series(n: int = 180) -> np.ndarray:
    rng = np.random.default_rng(7)
    t = np.arange(n)
    return 40 + 0.05 * t + 4 * np.sin(2 * np.pi * t / 7) + rng.normal(0, 1.2, n)


def lag_matrix(values: np.ndarray, lags: int = 7):
    rows, target = [], []
    for index in range(lags, len(values)):
        rows.append(values[index - lags : index])
        target.append(values[index])
    return np.array(rows), np.array(target)


def kaplan_meier(time: np.ndarray, event: np.ndarray) -> list[dict]:
    order = np.argsort(time)
    time, event = time[order], event[order]
    survival = 1.0
    rows = []
    n = len(time)
    for index, (moment, happened) in enumerate(zip(time, event)):
        at_risk = n - index
        if happened:
            survival *= 1 - 1 / at_risk
            rows.append({"time": int(moment), "survival": round(float(survival), 3)})
    return rows


def run() -> dict:
    values = series()
    x, y = lag_matrix(values)
    split = int(len(y) * 0.7)
    model = Ridge(alpha=1.0).fit(x[:split], y[:split])
    pred = model.predict(x[split:])
    naive = x[split:, -7]
    model_mae = float(np.mean(np.abs(y[split:] - pred)))
    naive_mae = float(np.mean(np.abs(y[split:] - naive)))
    residual = y[:split] - model.predict(x[:split])
    raw_p90 = pred + np.quantile(residual, 0.90)
    raw_coverage = float(np.mean(y[split:] <= raw_p90))
    scale = 1.0
    calibrated = raw_coverage
    while calibrated < 0.90 and scale < 3:
        scale += 0.1
        calibrated = float(np.mean(y[split:] <= pred + scale * np.quantile(residual, 0.90)))
    q50 = QuantileRegressor(quantile=0.5, alpha=0.0, solver="highs").fit(x[:split], y[:split])
    q90 = QuantileRegressor(quantile=0.9, alpha=0.0, solver="highs").fit(x[:split], y[:split])
    p50 = float(q50.predict(x[-1:])[0])
    p90 = float(q90.predict(x[-1:])[0])
    capacity = 48.0
    decision = "aumentar capacidade" if p90 > capacity else "manter capacidade"
    rng = np.random.default_rng(7)
    time = rng.integers(1, 13, 200)
    event = rng.random(200) < 0.35
    curve = kaplan_meier(time, event.astype(int))
    at_six = [row["survival"] for row in curve if row["time"] <= 6]
    retained = float(at_six[-1]) if at_six else 1.0
    npv = round(retained * 120 - 15, 3)
    report = {
        "model_mae": round(model_mae, 3),
        "naive_mae": round(naive_mae, 3),
        "raw_p90_coverage": round(raw_coverage, 3),
        "calibrated_p90_coverage": round(calibrated, 3),
        "scale": round(scale, 2),
        "quantile_p50": round(p50, 3),
        "quantile_p90": round(p90, 3),
        "capacity": capacity,
        "decision": decision,
        "km_month_6": retained,
        "npv": npv,
    }
    (ROOT / "docs").mkdir(exist_ok=True)
    (ROOT / "docs" / "metrics.json").write_text(json.dumps(report, indent=2) + "\n")
    return report


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
