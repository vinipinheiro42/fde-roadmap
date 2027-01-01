from pathlib import Path

HERE = Path(__file__).parent


def test_dashboard_files_exist_and_bff_exports_metrics():
    assert (HERE / "index.html").exists()
    assert (HERE / "styles.css").exists()
    assert "containment" in (HERE / "app.js").read_text(encoding="utf-8")
    text = (HERE / "bff.js").read_text(encoding="utf-8")
    assert "sessions" in text
