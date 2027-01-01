import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from experiment import generate, sample_size, two_proportion_z


def test_sample_size_grows_when_effect_shrinks():
    assert sample_size(0.16, 0.22) < sample_size(0.16, 0.18)


def test_stratified_assignment_keeps_both_arms():
    data = generate(200)
    assert set(data["treated"]) == {0, 1}
    assert set(data["stratum"]) == {0, 1}
    result = two_proportion_z(data["converted"], data["treated"])
    assert 0 <= result["p_value"] <= 1
