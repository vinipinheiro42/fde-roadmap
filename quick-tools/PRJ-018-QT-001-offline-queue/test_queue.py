from offline_queue import OfflineQueue


def test_sync_once():
    q = OfflineQueue()
    q.enqueue("e1")
    q.enqueue("e1")
    assert q.sync(False) == []
    assert q.sync(True) == ["e1"]
    assert q.sync(True) == []
