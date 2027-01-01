import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from causal import observational, psm, small_sample


def test_matching_uses_only_observed_rows():
    result = psm(observational(80))
    assert result["pairs"] > 0


def test_small_sample_is_marked_unreliable():
    assert small_sample()["reliable"] is False
