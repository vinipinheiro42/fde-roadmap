"""T-Learner sintetico, calibracao e drift de media."""

from __future__ import annotations

import numpy as np
from sklearn.linear_model import LogisticRegression


def generate(n: int = 600, seed: int = 11, shift: float = 0.0) -> dict:
    rng = np.random.default_rng(seed)
    x = rng.normal(shift, 1.0, n)
    treated = rng.integers(0, 2, n)
    logits = -0.4 + 0.8 * x + treated * (0.6 + 0.5 * (x > 0))
    retain = rng.binomial(1, 1 / (1 + np.exp(-logits)))
    return {"x": x.reshape(-1, 1), "treated": treated, "retain": retain}


def fit_tlearner(data: dict) -> tuple[LogisticRegression, LogisticRegression]:
    control = LogisticRegression().fit(data["x"][data["treated"] == 0], data["retain"][data["treated"] == 0])
    treated = LogisticRegression().fit(data["x"][data["treated"] == 1], data["retain"][data["treated"] == 1])
    return control, treated


def uplift(control: LogisticRegression, treated: LogisticRegression, x: np.ndarray) -> np.ndarray:
    return treated.predict_proba(x)[:, 1] - control.predict_proba(x)[:, 1]


def calibration(prob: np.ndarray, y: np.ndarray, bins: int = 5) -> list[dict]:
    edges = np.linspace(0, 1, bins + 1)
    rows = []
    for low, high in zip(edges[:-1], edges[1:]):
        mask = (prob >= low) & (prob < high if high < 1 else prob <= high)
        if not mask.any():
            continue
        rows.append({
            "bin": [round(float(low), 2), round(float(high), 2)],
            "predicted": round(float(prob[mask].mean()), 3),
            "observed": round(float(y[mask].mean()), 3),
            "n": int(mask.sum()),
        })
    return rows


def drift(reference: np.ndarray, current: np.ndarray, limit: float = 0.3) -> dict:
    delta = abs(float(current.mean() - reference.mean()))
    return {"mean_shift": round(delta, 3), "drift": delta > limit}
