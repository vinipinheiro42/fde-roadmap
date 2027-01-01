from a2a import send_task


def test_two_agents_return_artifacts():
    attend = send_task("attend", {"task_id": "t1", "customer_id": "AUR-C001"})
    collect = send_task("collect", {"task_id": "t2", "customer_id": "AUR-C002"})
    assert attend["artifact"]["status"] == "UNDER_REVIEW"
    assert collect["artifact"]["overdue"] is True
    assert attend["card"]["name"] == "attend"
