from pathlib import Path

HERE = Path(__file__).parent


def test_handoff_and_tier_docs():
    assert "Deployment Strategist" in (HERE / "handoff.md").read_text(encoding="utf-8")
    assert "software corporativo" in (HERE / "tiers.md").read_text(encoding="utf-8")
