"""Backtest de serie sintetica com TimeSeriesSplit e intervalos."""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np
from sklearn.linear_model import Ridge
from sklearn.model_selection import TimeSeriesSplit

ROOT = Path(__file__).resolve().parents[1]


def series(n: int = 180) -> np.ndarray:
    rng = np.random.default_rng(7)
    t = np.arange(n)
    return 40 + 0.05 * t + 4 * np.sin(2 * np.pi * t / 7) + rng.normal(0, 1.2, n)


def lag_matrix(values: np.ndarray, lags: int = 7) -> tuple[np.ndarray, np.ndarray]:
    rows = []
    target = []
    for index in range(lags, len(values)):
        rows.append(values[index - lags : index])
        target.append(values[index])
    return np.array(rows), np.array(target)


def backtest() -> dict:
    values = series()
    features, target = lag_matrix(values)
    splitter = TimeSeriesSplit(n_splits=4)
    maes = []
    residuals = []
    covered = 0
    total = 0
    last = {}
    for train_idx, test_idx in splitter.split(features):
        model = Ridge(alpha=1.0)
        model.fit(features[train_idx], target[train_idx])
        train_pred = model.predict(features[train_idx])
        fold_residuals = target[train_idx] - train_pred
        p50_shift = float(np.quantile(fold_residuals, 0.50))
        p90_shift = float(np.quantile(fold_residuals, 0.90))
        pred = model.predict(features[test_idx])
        actual = target[test_idx]
        maes.append(float(np.mean(np.abs(actual - pred))))
        residuals.extend((actual - pred).tolist())
        p50 = pred + p50_shift
        p90 = pred + p90_shift
        covered += int(np.sum(actual <= p90))
        total += len(actual)
        last = {
            "p50": round(float(p50[-1]), 3),
            "p90": round(float(p90[-1]), 3),
            "actual": round(float(actual[-1]), 3),
        }
    return {
        "folds": 4,
        "mae_mean": round(float(np.mean(maes)), 3),
        "p90_coverage": round(covered / total, 3),
        "last_point": last,
        "series": "sintetica, 180 dias, sazonalidade semanal",
    }


def main() -> dict:
    report = backtest()
    (ROOT / "docs").mkdir(exist_ok=True)
    (ROOT / "docs" / "backtest.json").write_text(json.dumps(report, indent=2) + "\n")
    return report


if __name__ == "__main__":
    print(json.dumps(main(), indent=2))
