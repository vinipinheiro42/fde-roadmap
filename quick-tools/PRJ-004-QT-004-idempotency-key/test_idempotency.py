import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "PRJ-004-QT-001-sharing-visibility"))
import sharing
from idempotency import remember


def setup_module():
    sharing.apply_schema()


def test_repeated_write_does_not_duplicate():
    conn = sharing.connect()
    calls = {"n": 0}

    def produce():
        calls["n"] += 1
        return {"actor_id": "mgr_ana", "customer_id": "AUR-C001", "note": "contato"}

    first = remember(conn, "idem-1", produce)
    second = remember(conn, "idem-1", produce)
    assert first["replayed"] is False
    assert second["replayed"] is True
    assert calls["n"] == 1
    conn.close()
