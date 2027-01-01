import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from ops import generate, psi


def test_psi_rises_when_the_feature_shifts():
    base, _ = generate(300, 1)
    shifted, _ = generate(300, 2, shift=1.5)
    assert psi(base[:, 0], shifted[:, 0]) > psi(base[:, 0], base[:, 0])
