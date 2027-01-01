import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from credit import generate, threshold_by_cost
import numpy as np


def test_default_rate_is_imbalanced():
    data = generate(400)
    assert data["default"].mean() < 0.4


def test_higher_false_negative_cost_lowers_threshold():
    y = np.array([0, 0, 1, 1])
    prob = np.array([0.2, 0.4, 0.35, 0.8])
    cheap = threshold_by_cost(y, prob, cost_fp=1, cost_fn=1)
    expensive = threshold_by_cost(y, prob, cost_fp=1, cost_fn=8)
    assert expensive["threshold"] <= cheap["threshold"]
