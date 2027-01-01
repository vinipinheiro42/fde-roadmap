from pathlib import Path

from kit import REQUIRED, TEMPLATES_DIR, delta_sentence, missing_files


def test_templates_exist():
    for name in REQUIRED:
        assert (TEMPLATES_DIR / name).exists()


def test_missing_files_detects_gap(tmp_path: Path):
    (tmp_path / "brief.md").write_text("x", encoding="utf-8")
    missing = missing_files(tmp_path)
    assert "delta.md" in missing
    assert "brief.md" not in missing


def test_delta_sentence_reads_first_content_line(tmp_path: Path):
    (tmp_path / "delta.md").write_text(
        "# Delta\n\nO Delta, em uma frase:\n\nO atendente abre tres telas para uma pergunta.\n",
        encoding="utf-8",
    )
    assert "tres telas" in delta_sentence(tmp_path)
