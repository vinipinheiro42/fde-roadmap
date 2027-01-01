import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from run import demo


def test_unified_profile_and_restricted_view():
    attendant = demo("attendant")
    supervisor = demo("supervisor")
    assert attendant["profiles"] == 3
    assert attendant["quality"]["merged_groups"] >= 1
    assert "phone" not in attendant["view"]
    assert "phone" in supervisor["view"]
