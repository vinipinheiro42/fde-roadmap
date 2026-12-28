from decimal import Decimal

from db_rls import ClaimsRepository, create_seeded_db


# --- PARTE A: SQL PARAMETRIZADO + RLS (SEM RAG) ---

def test_rls_attendant_sp_sees_only_sp_claims_with_exact_amounts():
    repo = ClaimsRepository(create_seeded_db())
    summary = repo.get_claims_summary("usr_ana_sp", "POL-SP-2026-001")

    assert summary.claim_count == 2
    assert summary.total_paid_brl == Decimal("14250.50")
    assert summary.total_open_reserve_brl == Decimal("6800.25")
    assert all(c.region_state == "SP" for c in summary.claims)


def test_rls_attendant_sp_cannot_see_rj_claims():
    repo = ClaimsRepository(create_seeded_db())
    summary = repo.get_claims_summary("usr_ana_sp", "POL-RJ-2026-002")

    assert summary.claim_count == 0
    assert summary.total_paid_brl == Decimal("0.00")
    assert summary.total_open_reserve_brl == Decimal("0.00")


def test_rls_supervisor_sees_rj_claims_with_exact_reserve():
    repo = ClaimsRepository(create_seeded_db())
    summary = repo.get_claims_summary("usr_carla_sup", "POL-RJ-2026-002")

    assert summary.claim_count == 1
    assert summary.total_open_reserve_brl == Decimal("52000.00")
    assert summary.claims[0].claim_id == "CLM-RJ-201"


def test_sql_injection_is_blocked_by_bound_parameters():
    repo = ClaimsRepository(create_seeded_db())
    summary = repo.get_claims_summary("usr_ana_sp", "POL-RJ-2026-002' OR '1'='1")

    assert summary.claim_count == 0
