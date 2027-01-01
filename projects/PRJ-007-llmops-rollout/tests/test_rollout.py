import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from rollout import decide


def test_expansion_requires_gate_and_agreement():
    hold = decide(0.9, 0.8, 80, 100)
    go = decide(0.9, 0.95, 80, 100)
    assert hold["expand"] is False
    assert go["expand"] is True
    assert go["shadow"]["acted"] is False
