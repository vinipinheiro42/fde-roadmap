import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from engage import run


def test_case_crosses_two_agents_and_second_client_is_config_only():
    full = run("grupo-aurora", "AUR-C001")
    slim = run("cooperativa-serra", "AUR-C001")
    assert len(full["artifacts"]) == 2
    assert len(slim["artifacts"]) == 1
    assert full["approved"] is False
    assert full["chain_ok"] is True
