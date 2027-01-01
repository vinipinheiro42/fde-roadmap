import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "PRJ-004-QT-001-sharing-visibility"))
import sharing
from matrix import run_matrix


def setup_module():
    sharing.apply_schema()


def test_matrix_all_pass():
    report = run_matrix()
    assert report["passed"] == report["total"]
