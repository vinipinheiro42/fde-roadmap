"""Testes do Runner Formal de UAT (PRJ-001-QT-007)."""

from uat_runner import run_uat


def test_uat_all_three_stakeholders_approved():
    report = run_uat()
    assert report["verdict"] == "PASSED / GO FOR WEEK 3"
    assert report["approved_stakeholders"] == 3
    assert report["total_stakeholders"] == 3
    assert report["passed_criteria"] == 9
    assert report["total_criteria"] == 9
