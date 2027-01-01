from pathlib import Path

from runner import load_cases


def test_loads_five_cases():
    cases = load_cases(Path(__file__).parent / "cases.yaml")
    assert len(cases) == 5
    assert cases[0]["expected_actions"] == ["get_dispute_status"]
    assert cases[4]["expected_subagent"] == "blocked"
