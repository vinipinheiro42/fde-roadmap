from store import CaseStore


def test_put_get_flexible_fields(tmp_path):
    store = CaseStore(tmp_path / "cases.json")
    store.put("c1", {"merchant": "a", "score": 0.2, "extra": {"note": "x"}})
    got = store.get("c1")
    assert got["extra"]["note"] == "x"
    assert store.get("missing") is None
