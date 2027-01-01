from idempotency import apply_once


def test_second_key_is_ignored():
    seen: set[str] = set()
    assert apply_once(seen, "k1") is True
    assert apply_once(seen, "k1") is False
