from multiturn import score


def test_multiturn_requires_every_turn():
    good = score([{"got": "status", "expected": "status"}, {"got": "handoff", "expected": "handoff"}])
    bad = score([{"got": "status", "expected": "status"}, {"got": "open", "expected": "handoff"}])
    assert good["passed"] is True
    assert bad["passed"] is False
