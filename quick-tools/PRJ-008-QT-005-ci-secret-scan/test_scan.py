from pathlib import Path

from scan import scan


def test_scan_finds_planted_key_and_clean_tree(tmp_path: Path):
    (tmp_path / "ok.txt").write_text("sem segredo", encoding="utf-8")
    assert scan(tmp_path) == []
    (tmp_path / "bad.txt").write_text("AKIAIOSFODNN7EXAMPLE", encoding="utf-8")
    assert "bad.txt" in scan(tmp_path)


def test_repo_has_no_obvious_secrets():
    root = Path(__file__).resolve().parents[2]
    assert scan(root) == []
