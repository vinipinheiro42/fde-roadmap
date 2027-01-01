import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from wer import wer


def test_identical_text_has_zero_wer():
    assert wer("quero contestar a compra", "Quero contestar a compra.") == 0.0


def test_one_substitution():
    assert wer("quero saber o saldo", "quero saber do saldo") == 0.25
