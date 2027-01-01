import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from forecast import backtest


def test_backtest_reports_intervals_and_positive_mae():
    report = backtest()
    assert report["folds"] == 4
    assert report["mae_mean"] > 0
    assert 0 <= report["p90_coverage"] <= 1
    assert report["last_point"]["p90"] >= report["last_point"]["p50"]
