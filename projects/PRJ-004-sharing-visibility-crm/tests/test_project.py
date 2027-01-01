import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3] / "quick-tools" / "PRJ-004-QT-001-sharing-visibility"
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import sharing
from agent import ask


def setup_module():
    sharing.apply_schema()


def test_three_users_see_different_answers():
    a = ask("mgr_ana", "AUR-C001")
    p = ask("ptr_caio", "AUR-C001")
    b = ask("mgr_bruno", "AUR-C001")
    assert a["ok"] and p["ok"]
    assert "email" in a["answer"]
    assert "email" not in p["answer"]
    assert b["ok"] is False


def test_service_mode_does_not_use_manager_fields():
    rec = ask("mgr_ana", "AUR-C001", mode="service")
    assert rec["ok"] is True
    assert "email" not in rec["answer"]
