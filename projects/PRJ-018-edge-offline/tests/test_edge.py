from pathlib import Path

from src.edge import EdgeQueue


def test_offline_holds_and_sync_is_idempotent(tmp_path: Path):
    queue = EdgeQueue(tmp_path / "queue.json")
    queue.enqueue("e1", "contestacao")
    queue.enqueue("e1", "contestacao")
    assert queue.sync(online=False) == []
    assert queue.sync(online=True) == ["e1"]
    assert queue.sync(online=True) == []
