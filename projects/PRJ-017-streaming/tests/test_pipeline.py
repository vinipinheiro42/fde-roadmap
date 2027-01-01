from pathlib import Path

from src.pipeline import load


def test_duplicate_event_loads_once(tmp_path: Path):
    messages = [
        '{"event_id":"e1","amount":10}',
        '{"event_id":"e1","amount":10}',
        '{"event_id":"e2","amount":20}',
    ]
    assert load(messages, tmp_path / "wh.duckdb") == 2


def test_bad_message_goes_to_dead_letter(tmp_path: Path):
    db = tmp_path / "wh.duckdb"
    assert load(['{"event_id":"e1","amount":10}', "nao-e-json"], db) == 1
    assert "nao-e-json" in db.with_suffix(".dead.json").read_text()
