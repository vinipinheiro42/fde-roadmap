"""Compara S-Learner, X-Learner e floresta de uplift em dados sinteticos."""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import LogisticRegression

ROOT = Path(__file__).resolve().parents[1]


def generate(n: int = 800, seed: int = 11) -> dict:
    rng = np.random.default_rng(seed)
    x = rng.normal(0, 1, n)
    treated = rng.integers(0, 2, n)
    tau = 0.08 + 0.10 * (x > 0)
    base = 1 / (1 + np.exp(-(-0.3 + 0.7 * x)))
    prob = np.clip(base + treated * tau, 0.01, 0.99)
    y = rng.binomial(1, prob)
    return {"x": x.reshape(-1, 1), "treated": treated, "y": y, "tau": tau}


def s_learner(data: dict) -> np.ndarray:
    features = np.column_stack([data["x"][:, 0], data["treated"]])
    model = LogisticRegression().fit(features, data["y"])
    treated = np.column_stack([data["x"][:, 0], np.ones(len(data["y"]))])
    control = np.column_stack([data["x"][:, 0], np.zeros(len(data["y"]))])
    return model.predict_proba(treated)[:, 1] - model.predict_proba(control)[:, 1]


def x_learner(data: dict) -> np.ndarray:
    x, t, y = data["x"], data["treated"], data["y"]
    mu0 = LogisticRegression().fit(x[t == 0], y[t == 0])
    mu1 = LogisticRegression().fit(x[t == 1], y[t == 1])
    d1 = y[t == 1] - mu0.predict_proba(x[t == 1])[:, 1]
    d0 = mu1.predict_proba(x[t == 0])[:, 1] - y[t == 0]
    tau1 = RandomForestRegressor(n_estimators=40, random_state=11).fit(x[t == 1], d1)
    tau0 = RandomForestRegressor(n_estimators=40, random_state=11).fit(x[t == 0], d0)
    return 0.5 * (tau0.predict(x) + tau1.predict(x))


def causal_forest(data: dict) -> np.ndarray:
    x, t, y = data["x"], data["treated"], data["y"]
    left = RandomForestRegressor(n_estimators=60, min_samples_leaf=8, random_state=11).fit(x[t == 0], y[t == 0])
    right = RandomForestRegressor(n_estimators=60, min_samples_leaf=8, random_state=11).fit(x[t == 1], y[t == 1])
    return right.predict(x) - left.predict(x)


def qini_auuc(y: np.ndarray, treated: np.ndarray, score: np.ndarray) -> dict:
    order = np.argsort(-score)
    y, treated = y[order], treated[order]
    gains = []
    treated_y = control_y = treated_n = control_n = 0
    for index in range(len(y)):
        if treated[index] == 1:
            treated_y += y[index]
            treated_n += 1
        else:
            control_y += y[index]
            control_n += 1
        rate_t = treated_y / treated_n if treated_n else 0
        rate_c = control_y / control_n if control_n else 0
        gains.append((rate_t - rate_c) * (index + 1))
    auuc = float(np.trapezoid(gains) / len(gains))
    random = float(gains[-1] / 2)
    return {"auuc": round(auuc, 3), "qini": round(auuc - random, 3)}


def deciles(y: np.ndarray, treated: np.ndarray, score: np.ndarray) -> list[dict]:
    order = np.argsort(-score)
    rows = []
    for rank, chunk in enumerate(np.array_split(order, 10), start=1):
        mask_t = treated[chunk] == 1
        mask_c = treated[chunk] == 0
        lift = float(y[chunk][mask_t].mean() - y[chunk][mask_c].mean()) if mask_t.any() and mask_c.any() else 0.0
        rows.append({"decile": rank, "lift": round(lift, 3), "n": int(len(chunk))})
    return rows


def policy(score: np.ndarray, value: float = 10.0, cost: float = 1.2) -> dict:
    treat = np.asarray(score) * value > cost
    return {"share_treated": round(float(treat.mean()), 3), "cost": cost, "value": value}


def run() -> dict:
    data = generate()
    models = {
        "s_learner": s_learner(data),
        "x_learner": x_learner(data),
        "causal_forest": causal_forest(data),
    }
    report = {"n": 800, "models": {}}
    for name, score in models.items():
        report["models"][name] = {
            "uplift_mean": round(float(score.mean()), 3),
            **qini_auuc(data["y"], data["treated"], score),
            "top_decile_lift": deciles(data["y"], data["treated"], score)[0]["lift"],
            "policy": policy(score),
        }
    report["deciles_s_learner"] = deciles(data["y"], data["treated"], models["s_learner"])
    (ROOT / "docs").mkdir(exist_ok=True)
    (ROOT / "docs" / "metrics.json").write_text(json.dumps(report, indent=2) + "\n")
    return report


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
