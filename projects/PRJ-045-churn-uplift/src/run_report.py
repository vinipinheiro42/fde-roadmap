from __future__ import annotations

import json
from pathlib import Path

from uplift import calibration, drift, fit_tlearner, generate, uplift

ROOT = Path(__file__).resolve().parents[1]


def main() -> dict:
    data = generate()
    control, treated = fit_tlearner(data)
    scores = uplift(control, treated, data["x"])
    control_mask = data["treated"] == 0
    control_prob = control.predict_proba(data["x"][control_mask])[:, 1]
    shifted = generate(seed=12, shift=0.8)
    report = {
        "n": int(len(scores)),
        "uplift_mean": round(float(scores.mean()), 3),
        "uplift_positive_share": round(float((scores > 0).mean()), 3),
        "calibration": calibration(control_prob, data["retain"][control_mask]),
        "drift_same": drift(data["x"], generate(seed=13)["x"]),
        "drift_shifted": drift(data["x"], shifted["x"]),
    }
    (ROOT / "docs").mkdir(exist_ok=True)
    (ROOT / "docs" / "metrics.json").write_text(json.dumps(report, indent=2) + "\n")
    return report


if __name__ == "__main__":
    print(json.dumps(main(), indent=2))
