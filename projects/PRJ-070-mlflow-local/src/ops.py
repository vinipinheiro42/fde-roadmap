"""Registro local, champion/challenger, PSI e rollback."""

from __future__ import annotations

import json
from pathlib import Path

import mlflow
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score

ROOT = Path(__file__).resolve().parents[1]
TRACKING = ROOT / "mlflow.db"


def generate(n: int, seed: int, shift: float = 0.0, flip: bool = False):
    rng = np.random.default_rng(seed)
    x = rng.normal(shift, 1.0, n)
    logits = -0.2 + 1.1 * x
    if flip:
        logits = -logits
    y = rng.binomial(1, 1 / (1 + np.exp(-logits)))
    return x.reshape(-1, 1), y


def psi(expected: np.ndarray, actual: np.ndarray, bins: int = 8) -> float:
    edges = np.quantile(expected, np.linspace(0, 1, bins + 1))
    edges[0], edges[-1] = -np.inf, np.inf
    e_counts = np.histogram(expected, edges)[0] / len(expected)
    a_counts = np.histogram(actual, edges)[0] / len(actual)
    e_counts = np.clip(e_counts, 1e-4, None)
    a_counts = np.clip(a_counts, 1e-4, None)
    return float(np.sum((a_counts - e_counts) * np.log(a_counts / e_counts)))


def fit(x, y):
    return LogisticRegression().fit(x, y)


def run() -> dict:
    mlflow.set_tracking_uri(f"sqlite:///{TRACKING}")
    mlflow.set_experiment("prj070")
    clients = {}
    for name, seed in (("banco-lab", 1), ("credor-lab", 2)):
        x, y = generate(400, seed)
        model = fit(x, y)
        auc = float(roc_auc_score(y, model.predict_proba(x)[:, 1]))
        with mlflow.start_run(run_name=name):
            mlflow.log_metric("auc", auc)
            mlflow.sklearn.log_model(model, "model")
        clients[name] = round(auc, 3)
    x_champ, y_champ = generate(400, 1)
    champion = fit(x_champ, y_champ)
    challenger = fit(*generate(400, 1, shift=0.0))
    champ_auc = float(roc_auc_score(y_champ, champion.predict_proba(x_champ)[:, 1]))
    chall_auc = float(roc_auc_score(y_champ, challenger.predict_proba(x_champ)[:, 1]))
    promoted = "challenger" if chall_auc > champ_auc else "champion"
    rolled_back = "champion"
    drifted, _ = generate(400, 9, shift=1.4)
    psi_value = psi(x_champ[:, 0], drifted[:, 0])
    x_flip, y_flip = generate(400, 4, flip=True)
    concept_auc = float(roc_auc_score(y_flip, champion.predict_proba(x_flip)[:, 1]))
    report = {
        "client_auc": clients,
        "champion_auc": round(champ_auc, 3),
        "challenger_auc": round(chall_auc, 3),
        "promoted": promoted,
        "rollback": rolled_back,
        "psi": round(psi_value, 3),
        "concept_auc": round(concept_auc, 3),
        "served_probability": round(float(champion.predict_proba([[0.2]])[0, 1]), 3),
    }
    (ROOT / "docs").mkdir(exist_ok=True)
    (ROOT / "docs" / "metrics.json").write_text(json.dumps(report, indent=2) + "\n")
    return report


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
