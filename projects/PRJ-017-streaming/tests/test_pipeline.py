from pathlib import Path

from src.pipeline import load


def test_duplicate_event_loads_once(tmp_path: Path):
    messages = [
        '{"event_id":"e1","amount":10}',
        '{"event_id":"e1","amount":10}',
        '{"event_id":"e2","amount":20}',
    ]
    assert load(messages, tmp_path / "wh.duckdb") == 2
