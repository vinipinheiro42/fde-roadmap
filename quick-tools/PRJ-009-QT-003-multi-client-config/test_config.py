from config import load


def test_second_client_changes_only_config():
    a = load("grupo-aurora")
    b = load("cooperativa-serra")
    assert a["tenant"] != b["tenant"]
    assert "collect" in a["agents"]
    assert b["agents"] == "attend"
