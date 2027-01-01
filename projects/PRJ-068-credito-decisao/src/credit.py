"""Decisao de credito sintetica de um credor ficticio."""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import shap
from sklearn.cluster import KMeans
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import average_precision_score, brier_score_loss
from sklearn.model_selection import train_test_split

ROOT = Path(__file__).resolve().parents[1]


def generate(n: int = 1200, seed: int = 5) -> dict:
    rng = np.random.default_rng(seed)
    month = rng.integers(1, 13, n)
    income = rng.normal(5000, 1200, n)
    utilization = np.clip(rng.normal(0.45, 0.2, n), 0, 1)
    late = rng.poisson(0.6, n)
    logit = -2.2 + 2.4 * utilization + 0.35 * late - 0.00025 * income
    default = rng.binomial(1, 1 / (1 + np.exp(-logit)))
    return {"month": month, "income": income, "utilization": utilization, "late": late, "default": default}


def features(data: dict) -> np.ndarray:
    return np.column_stack([data["income"], data["utilization"], data["late"], data["month"]])


def eda(data: dict) -> dict:
    return {
        "n": int(len(data["default"])),
        "default_rate": round(float(data["default"].mean()), 3),
        "utilization_mean": round(float(data["utilization"].mean()), 3),
        "late_mean": round(float(data["late"].mean()), 3),
    }


def threshold_by_cost(y: np.ndarray, prob: np.ndarray, cost_fp: float = 1.0, cost_fn: float = 8.0) -> dict:
    best = {"threshold": 0.5, "cost": float("inf")}
    for threshold in np.linspace(0.05, 0.95, 19):
        pred = prob >= threshold
        fp = np.sum((pred == 1) & (y == 0))
        fn = np.sum((pred == 0) & (y == 1))
        cost = cost_fp * fp + cost_fn * fn
        if cost < best["cost"]:
            best = {"threshold": round(float(threshold), 2), "cost": float(cost)}
    return best


def run() -> dict:
    data = generate()
    x = features(data)
    y = data["default"]
    x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.3, random_state=5, stratify=y)
    logit = LogisticRegression(max_iter=400, class_weight="balanced").fit(x_train, y_train)
    boost = HistGradientBoostingClassifier(max_depth=3, random_state=5).fit(x_train, y_train)
    logit_prob = logit.predict_proba(x_test)[:, 1]
    boost_prob = boost.predict_proba(x_test)[:, 1]
    explainer = shap.Explainer(boost.predict_proba, x_train[:80])
    values = explainer(x_test[:40])
    shap_mean = np.abs(values.values[:, :, 1]).mean(axis=0)
    leak = np.column_stack([x, y])
    leak_model = LogisticRegression(max_iter=400).fit(leak, y)
    time_train = data["month"] <= 8
    time_model = HistGradientBoostingClassifier(max_depth=3, random_state=5).fit(x[time_train], y[time_train])
    clusters = KMeans(n_clusters=3, n_init=10, random_state=5).fit(x)
    report = {
        "eda": eda(data),
        "logit_pr_auc": round(float(average_precision_score(y_test, logit_prob)), 3),
        "boost_pr_auc": round(float(average_precision_score(y_test, boost_prob)), 3),
        "boost_brier": round(float(brier_score_loss(y_test, boost_prob)), 3),
        "shap_mean_abs": {
            "income": round(float(shap_mean[0]), 4),
            "utilization": round(float(shap_mean[1]), 4),
            "late": round(float(shap_mean[2]), 4),
            "month": round(float(shap_mean[3]), 4),
        },
        "threshold": threshold_by_cost(y_test, boost_prob),
        "cluster_sizes": [int(np.sum(clusters.labels_ == k)) for k in range(3)],
        "leak_accuracy": round(float(leak_model.score(leak, y)), 3),
        "time_pr_auc": round(float(average_precision_score(y[~time_train], time_model.predict_proba(x[~time_train])[:, 1])), 3),
    }
    (ROOT / "docs").mkdir(exist_ok=True)
    (ROOT / "docs" / "metrics.json").write_text(json.dumps(report, indent=2) + "\n")
    (ROOT / "docs" / "eda.md").write_text(
        "# EDA\n\n"
        f"- Linhas: {report['eda']['n']}\n"
        f"- Taxa de default: {report['eda']['default_rate']}\n"
        f"- Utilizacao media: {report['eda']['utilization_mean']}\n"
        f"- Atrasos medios: {report['eda']['late_mean']}\n"
    )
    return report


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
