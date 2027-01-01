from pathlib import Path

from src.edge import EdgeQueue


def test_offline_holds_and_sync_is_idempotent(tmp_path: Path):
    queue = EdgeQueue(tmp_path / "queue.json")
    queue.enqueue("e1", "contestacao")
    queue.enqueue("e1", "contestacao")
    assert queue.sync(online=False) == []
    assert queue.sync(online=True) == ["e1"]
    assert queue.sync(online=True) == []


def test_different_payload_is_conflict_and_is_not_synced(tmp_path: Path):
    queue = EdgeQueue(tmp_path / "queue.json")
    assert queue.enqueue("e1", "contestacao") == "queued"
    assert queue.enqueue("e1", "outro") == "conflict"
    assert queue.sync(online=True) == []
