from pathlib import Path

from src.pipeline import lag, load, merge_fact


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


def test_negative_amount_is_dead_letter_and_merge_keeps_one_fact(tmp_path: Path):
    db = tmp_path / "wh.duckdb"
    assert load(['{"event_id":"e1","amount":-1}', '{"event_id":"e2","amount":20}'], db) == 1
    assert merge_fact(db, "load-1") == 1
    assert lag(produced=3, consumed=2) == 1
