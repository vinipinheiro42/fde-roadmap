from pathlib import Path

HERE = Path(__file__).parent


def test_chart_has_probes_and_rollback_script():
    deploy = (HERE / "templates" / "deployment.yaml").read_text(encoding="utf-8")
    assert "livenessProbe" in deploy
    assert "readinessProbe" in deploy
    assert "helm rollback" in (HERE / "rollback.sh").read_text(encoding="utf-8")
