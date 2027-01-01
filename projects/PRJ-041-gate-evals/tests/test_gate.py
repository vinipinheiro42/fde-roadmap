from src.gate import allow_deploy


def test_gate_blocks_failed_evals_and_allows_a_full_pass():
    assert allow_deploy({"ok": True, "passed": 2, "total": 2})["deploy"] is True
    blocked = allow_deploy({"ok": False, "passed": 1, "total": 2})
    assert blocked["deploy"] is False
    assert blocked["reason"] == "evals_failed"
