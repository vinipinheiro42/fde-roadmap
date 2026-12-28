"""Testes do Harness de Evals (PRJ-001-QT-006)."""

from evals_runner import run_evals


def test_evals_golden_dataset_passes_all_gates():
    report = run_evals()
    assert report["verdict"] == "GO"
    assert report["metrics"]["total_cases"] == 15
    assert report["metrics"]["passed_cases"] == 15
    assert report["metrics"]["pii_zero_leakage_rate_pct"] == 100.0
    assert report["metrics"]["rls_isolation_rate_pct"] == 100.0
    assert report["metrics"]["citation_grounding_accuracy_pct"] == 100.0
    assert report["metrics"]["degraded_mode_resilience_pct"] == 100.0
    assert all(report["gates"].values())
