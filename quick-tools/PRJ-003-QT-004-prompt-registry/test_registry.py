from registry import changelog, load


def test_versions_exist_and_differ():
    v1 = load("router_v1.txt")
    v2 = load("router_v2.txt")
    assert "v1" in v1 and "v2" in v2
    assert v1 != v2
    assert changelog() == ["router_v1.txt", "router_v2.txt"]
