"""Inferencia causal observacional em campanha sintetica de um banco ficticio."""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.neighbors import NearestNeighbors

ROOT = Path(__file__).resolve().parents[1]


def observational(n: int = 600, seed: int = 3) -> dict:
    rng = np.random.default_rng(seed)
    x = rng.normal(0, 1, n)
    propensity = 1 / (1 + np.exp(-(-0.2 + 0.9 * x)))
    treated = rng.random(n) < propensity
    y = 10 + 1.5 * x + treated * 2.0 + rng.normal(0, 1, n)
    return {"x": x.reshape(-1, 1), "treated": treated.astype(int), "y": y}


def naive_diff(data: dict) -> float:
    y, t = data["y"], data["treated"]
    return float(y[t == 1].mean() - y[t == 0].mean())


def psm(data: dict) -> dict:
    model = LogisticRegression().fit(data["x"], data["treated"])
    score = model.predict_proba(data["x"])[:, 1]
    treated = np.where(data["treated"] == 1)[0]
    control = np.where(data["treated"] == 0)[0]
    nn = NearestNeighbors(n_neighbors=1).fit(score[control].reshape(-1, 1))
    _, index = nn.kneighbors(score[treated].reshape(-1, 1))
    matched = control[index[:, 0]]
    effect = float((data["y"][treated] - data["y"][matched]).mean())
    return {"att": round(effect, 3), "pairs": int(len(treated))}


def did(seed: int = 3) -> dict:
    rng = np.random.default_rng(seed)
    rows = []
    for unit in range(40):
        treated_unit = unit < 20
        for period in (0, 1):
            y = 5 + 0.4 * period + (1.8 if treated_unit and period == 1 else 0) + rng.normal(0, 0.3)
            rows.append((treated_unit, period, y))
    arr = np.array(rows)
    def mean(treated_unit, period):
        mask = (arr[:, 0] == treated_unit) & (arr[:, 1] == period)
        return arr[mask, 2].mean()
    effect = (mean(1, 1) - mean(1, 0)) - (mean(0, 1) - mean(0, 0))
    return {"effect": round(float(effect), 3)}


def synthetic_control(seed: int = 3) -> dict:
    rng = np.random.default_rng(seed)
    donors = rng.normal(10, 0.4, size=(6, 8))
    treated = donors.mean(axis=0) + np.array([0, 0, 0, 0, 1.5, 1.6, 1.4, 1.7])
    pre = slice(0, 4)
    weights = np.ones(6) / 6
    synth_post = float((weights @ donors[:, 4:]).mean())
    treated_post = float(treated[4:].mean())
    return {"effect": round(treated_post - synth_post, 3), "pre_gap": round(float(treated[pre].mean() - (weights @ donors[:, pre]).mean()), 3)}


def holdout(seed: int = 3) -> dict:
    rng = np.random.default_rng(seed)
    before = rng.normal(20, 2, 80)
    after_treated = rng.normal(22.2, 2, 40)
    after_holdout = rng.normal(20.1, 2, 40)
    return {
        "before_after": round(float(after_treated.mean() - before.mean()), 3),
        "holdout_diff": round(float(after_treated.mean() - after_holdout.mean()), 3),
    }


def small_sample() -> dict:
    data = observational(n=24, seed=3)
    effect = naive_diff(data)
    return {"n": 24, "naive": round(effect, 3), "reliable": False, "reason": "menos de 30 linhas"}


def cohorts(data: dict) -> dict:
    high = data["x"][:, 0] > 0
    y, t = data["y"], data["treated"]
    def diff(mask):
        return float(y[mask & (t == 1)].mean() - y[mask & (t == 0)].mean())
    return {"high_x": round(diff(high), 3), "low_x": round(diff(~high), 3)}


def run() -> dict:
    data = observational()
    report = {
        "naive": round(naive_diff(data), 3),
        "psm": psm(data),
        "did": did(),
        "synthetic_control": synthetic_control(),
        "holdout": holdout(),
        "small_sample": small_sample(),
        "cohorts": cohorts(data),
        "true_effect_observational": 2.0,
    }
    (ROOT / "docs").mkdir(exist_ok=True)
    (ROOT / "docs" / "metrics.json").write_text(json.dumps(report, indent=2) + "\n")
    return report


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
