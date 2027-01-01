import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from gaps import pandas_polars, sources


def test_pandas_and_polars_agree():
    assert pandas_polars()["match"] is True


def test_core_ranks_first():
    assert sources()[0]["source"] == "core"
