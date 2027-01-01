"""Roda o experimento e grava o relatorio com os numeros obtidos."""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np

from experiment import bayes_lift, cuped, decide, generate

ROOT = Path(__file__).resolve().parents[1]


def main() -> dict:
    data = generate()
    raw = data["post"]
    adjusted = cuped(data["pre"], raw)
    treated = data["treated"].astype(float)
    raw_diff = float(raw[treated == 1].mean() - raw[treated == 0].mean())
    cuped_diff = float(adjusted[treated == 1].mean() - adjusted[treated == 0].mean())
    posterior = bayes_lift(adjusted, treated)
    decision = decide(posterior["p_lift_positive"], posterior["ci90"])
    report = {
        "n": int(len(raw)),
        "raw_diff": round(raw_diff, 3),
        "cuped_diff": round(cuped_diff, 3),
        "raw_var": round(float(np.var(raw, ddof=1)), 3),
        "cuped_var": round(float(np.var(adjusted, ddof=1)), 3),
        "posterior": {k: (round(v, 3) if isinstance(v, float) else [round(x, 3) for x in v]) for k, v in posterior.items()},
        "decision": decision,
        "rule": "seguir se P(lift>0) >= 0.95 e o limite inferior do IC 90% for maior que zero",
    }
    out = ROOT / "docs" / "decision.json"
    out.write_text(json.dumps(report, indent=2) + "\n")
    return report


if __name__ == "__main__":
    print(json.dumps(main(), indent=2))
