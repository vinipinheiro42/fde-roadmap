from regress import compare


def test_regression_blocks_release():
    assert compare({"pass_rate": 1.0}, {"pass_rate": 0.8})["gate"] == "NO-GO"
    assert compare({"pass_rate": 0.9}, {"pass_rate": 0.9})["gate"] == "GO"
