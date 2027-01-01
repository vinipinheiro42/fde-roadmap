import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from uplift import generate, policy, s_learner


def test_s_learner_returns_one_score_per_row():
    data = generate(120)
    score = s_learner(data)
    assert len(score) == 120


def test_policy_treats_only_when_uplift_pays_the_cost():
    decision = policy([0.2, 0.01], value=10, cost=1.2)
    assert decision["share_treated"] == 0.5
