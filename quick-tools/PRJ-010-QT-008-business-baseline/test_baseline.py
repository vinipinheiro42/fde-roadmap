from baseline import monthly_minutes


def test_baseline_uses_declared_premise():
    got = monthly_minutes(1000, 8, 0.7)
    assert got["human_minutes"] == 8000
    assert got["avoided_minutes_if_containment_holds"] == 5600
    assert "hipotese" in got["premise"]
