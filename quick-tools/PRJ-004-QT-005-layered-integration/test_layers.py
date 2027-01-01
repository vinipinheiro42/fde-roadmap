import sys
from pathlib import Path

from fastapi.testclient import TestClient

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "PRJ-004-QT-001-sharing-visibility"))
sys.path.insert(0, str(ROOT / "PRJ-004-QT-003-customer-identity"))

import sharing
from identity import issue_token
from app import app

client = TestClient(app)


def setup_module():
    sharing.apply_schema()


def test_experience_hides_other_portfolio_and_replay_is_safe():
    token_a = issue_token("mgr_ana", "portfolio_manager")
    token_b = issue_token("mgr_bruno", "portfolio_manager")
    denied = client.get("/experience/customers/AUR-C002", headers={"Authorization": f"Bearer {token_a}"})
    assert denied.status_code == 404
    ok = client.get("/system/customers/AUR-C002", headers={"Authorization": f"Bearer {token_b}"})
    assert ok.status_code == 200
    headers = {"Authorization": f"Bearer {token_a}", "Idempotency-Key": "note-1"}
    first = client.post("/process/notes", json={"customer_id": "AUR-C001", "note": "retorno"}, headers=headers)
    second = client.post("/process/notes", json={"customer_id": "AUR-C001", "note": "retorno"}, headers=headers)
    assert first.json()["replayed"] is False
    assert second.json()["replayed"] is True
