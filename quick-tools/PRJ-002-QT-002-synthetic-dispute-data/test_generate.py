from pathlib import Path

from generate import build_dataset, generate


def test_seed_is_stable():
    a = build_dataset(seed=42)
    b = build_dataset(seed=42)
    assert a["transactions"] == b["transactions"]
    assert a["disputes"][0]["kind"] == "FRAUD_UNAUTHORIZED"
    assert a["disputes"][1]["kind"] == "COMMERCIAL"


def test_includes_case_without_open_dispute_and_expired():
    data = build_dataset()
    customer_ids_with_dispute = {d["customer_id"] for d in data["disputes"]}
    assert "AUR-C003" not in customer_ids_with_dispute
    assert any(d["status"] == "EXPIRED" for d in data["disputes"])


def test_writes_sqlite_and_csv(tmp_path: Path):
    generate(tmp_path, seed=42)
    assert (tmp_path / "contestacao.db").exists()
    assert (tmp_path / "customers.csv").exists()
    assert (tmp_path / "disputes.json").exists()


def test_second_client_changes_ids_only():
    bank = build_dataset(client_id="banco-aurora")
    coop = build_dataset(client_id="cooperativa-serra-azul")
    assert bank["customers"][0]["customer_id"].startswith("AUR-")
    assert coop["customers"][0]["customer_id"].startswith("SER-")
    assert bank["disputes"][0]["dispute_id"] == coop["disputes"][0]["dispute_id"]
