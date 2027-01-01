from src.evals import score
from src.supervisor import run


def test_status_does_not_need_approval():
    result = run({"task_id": "t1", "kind": "status"}, approved=False)
    assert result["executed"] is True
    assert result["artifact"]["status"] == "UNDER_REVIEW"


def test_trajectory_evals_pass():
    assert score()["ok"] is True
