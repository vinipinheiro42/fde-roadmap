"""Experimento sintetico com poder, estratos, guarda, bootstrap e leitura sequencial."""

from __future__ import annotations

import json
import math
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]


def sample_size(p1: float, p2: float, alpha: float = 0.05, power: float = 0.8) -> int:
    z_alpha = 1.959963984540054
    z_power = 0.841621233572914
    p = (p1 + p2) / 2
    numerator = z_alpha * math.sqrt(2 * p * (1 - p)) + z_power * math.sqrt(p1 * (1 - p1) + p2 * (1 - p2))
    n = (numerator / (p2 - p1)) ** 2
    return math.ceil(n)


def generate(n_per_arm: int, seed: int = 11) -> dict:
    rng = np.random.default_rng(seed)
    stratum = rng.integers(0, 2, n_per_arm * 2)
    treated = np.zeros(n_per_arm * 2, dtype=int)
    for value in (0, 1):
        idx = np.where(stratum == value)[0]
        chosen = rng.choice(idx, size=len(idx) // 2, replace=False)
        treated[chosen] = 1
    base = np.where(stratum == 1, 0.22, 0.12)
    prob = np.clip(base + treated * 0.06, 0, 1)
    converted = rng.random(len(prob)) < prob
    fraud = rng.random(len(prob)) < np.where(treated == 1, 0.031, 0.030)
    return {"stratum": stratum, "treated": treated, "converted": converted.astype(int), "fraud": fraud.astype(int)}


def two_proportion_z(success: np.ndarray, treated: np.ndarray) -> dict:
    c = success[treated == 0]
    t = success[treated == 1]
    p1, p2 = c.mean(), t.mean()
    p = success.mean()
    se = math.sqrt(p * (1 - p) * (1 / len(c) + 1 / len(t)))
    z = (p2 - p1) / se
    p_value = math.erfc(abs(z) / math.sqrt(2))
    return {"control": float(p1), "treatment": float(p2), "diff": float(p2 - p1), "z": float(z), "p_value": float(p_value)}


def bootstrap_diff(success: np.ndarray, treated: np.ndarray, draws: int = 2000, seed: int = 11) -> dict:
    rng = np.random.default_rng(seed)
    c = success[treated == 0]
    t = success[treated == 1]
    diffs = []
    for _ in range(draws):
        diffs.append(rng.choice(t, size=len(t), replace=True).mean() - rng.choice(c, size=len(c), replace=True).mean())
    low, high = np.quantile(diffs, [0.025, 0.975])
    return {"low": float(low), "high": float(high), "draws": draws}


def sequential(success: np.ndarray, treated: np.ndarray) -> dict:
    cuts = [0.5, 1.0]
    looks = []
    for cut in cuts:
        end = int(len(success) * cut)
        result = two_proportion_z(success[:end], treated[:end])
        looks.append({"share": cut, "p_value": result["p_value"], "uncorrected_stop": result["p_value"] < 0.05})
    return {"looks": looks, "bonferroni_alpha": 0.025, "decision_look": "final"}


def beta_posterior(success: np.ndarray, treated: np.ndarray, draws: int = 4000, seed: int = 11) -> dict:
    rng = np.random.default_rng(seed)
    c = success[treated == 0]
    t = success[treated == 1]
    control = rng.beta(1 + c.sum(), 1 + len(c) - c.sum(), draws)
    treatment = rng.beta(1 + t.sum(), 1 + len(t) - t.sum(), draws)
    lift = treatment - control
    return {"p_lift_positive": float((lift > 0).mean()), "lift_mean": float(lift.mean())}


def run() -> dict:
    n = sample_size(0.16, 0.22)
    data = generate(max(n, 400))
    primary = two_proportion_z(data["converted"], data["treated"])
    guard = two_proportion_z(data["fraud"], data["treated"])
    strata = {}
    for value in (0, 1):
        mask = data["stratum"] == value
        strata[str(value)] = two_proportion_z(data["converted"][mask], data["treated"][mask])["diff"]
    report = {
        "n_per_arm_planned": n,
        "n": int(len(data["treated"])),
        "strata_diff": strata,
        "primary": primary,
        "guardrail_fraud": guard,
        "guardrail_ok": guard["diff"] < 0.02,
        "bootstrap_95": bootstrap_diff(data["converted"], data["treated"]),
        "sequential": sequential(data["converted"], data["treated"]),
        "bayes": beta_posterior(data["converted"], data["treated"]),
    }
    (ROOT / "docs").mkdir(exist_ok=True)
    (ROOT / "docs" / "metrics.json").write_text(json.dumps(report, indent=2) + "\n")
    return report


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
