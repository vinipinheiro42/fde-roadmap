from pathlib import Path

HERE = Path(__file__).parent


def test_roleplay_and_report_exist():
    assert "modo sombra" in (HERE / "vp-roleplay.md").read_text(encoding="utf-8")
    assert "Decisao pedida" in (HERE / "executive-report.md").read_text(encoding="utf-8")
