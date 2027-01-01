import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from forecast import kaplan_meier


def test_kaplan_meier_starts_below_one_after_an_event():
    curve = kaplan_meier(np.array([1, 2, 3]), np.array([1, 0, 1]))
    assert curve[0]["survival"] < 1
