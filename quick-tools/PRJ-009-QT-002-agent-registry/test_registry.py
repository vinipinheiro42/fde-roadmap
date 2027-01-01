from registry import allowed, get


def test_registry_separates_mcp_and_a2a():
    assert get("mcp-attend")["protocol"] == "mcp"
    assert allowed("attend", "get_dispute_status") is True
    assert allowed("attend", "propose_open_dispute") is False
