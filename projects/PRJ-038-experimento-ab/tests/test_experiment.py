import numpy as np

from src.experiment import cuped, decide, generate


def test_cuped_reduces_variance_and_rule_holds_without_signal():
    data = generate()
    adjusted = cuped(data["pre"], data["post"])
    assert np.var(adjusted, ddof=1) < np.var(data["post"], ddof=1)
    assert decide(0.5, [-1.0, 1.0]) == "segurar"
    assert decide(0.99, [0.2, 2.0]) == "seguir"
