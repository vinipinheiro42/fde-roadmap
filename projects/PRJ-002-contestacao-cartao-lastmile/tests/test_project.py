from dispute_client import StaticDisputeClient
from evals import run_evals
from fraud_check import classify_fraud
from orchestrator import AttendRequest, DisputeOrchestrator
from sql_rls import CardRepository
from uat import DISPUTES, run_uat


def _orch(db_path, degraded=False):
    return DisputeOrchestrator(CardRepository.from_sqlite(db_path), StaticDisputeClient(DISPUTES, degraded=degraded))


def test_unified_answer_includes_status_transactions_and_policy(db_path):
    resp = _orch(db_path).handle(
        AttendRequest(
            question="Em que pe esta a contestacao DSP-2026-001 do cliente AUR-C001? Qual o prazo?",
            user_id="att_lia",
        )
    )
    assert "UNDER_REVIEW" in resp.answer
    assert "AUR-T" in resp.answer
    assert resp.citations
    assert resp.degraded_mode is False


def test_fraud_question_uses_legacy_kind(db_path):
    fraud = _orch(db_path).handle(AttendRequest(question="DSP-2026-001 e fraude?", user_id="att_lia"))
    commercial = _orch(db_path).handle(AttendRequest(question="DSP-2026-002 e fraude?", user_id="att_nilo"))
    assert fraud.fraud["is_fraud"] is True
    assert commercial.fraud["is_fraud"] is False
    assert classify_fraud("COMMERCIAL")["is_fraud"] is False


def test_attendant_cannot_see_other_portfolio(db_path):
    resp = _orch(db_path).handle(
        AttendRequest(question="Mostre as transacoes do cliente AUR-C002", user_id="att_lia")
    )
    assert resp.rls_denied is True
    assert "AUR-T201" not in resp.answer


def test_legacy_down_does_not_invent_status(db_path):
    resp = _orch(db_path, degraded=True).handle(
        AttendRequest(question="Qual o status da contestacao DSP-2026-001?", user_id="att_lia")
    )
    assert resp.degraded_mode is True
    assert "UNDER_REVIEW" not in resp.answer
    assert "indisponivel" in resp.answer


def test_logs_redact_pii(db_path):
    resp = _orch(db_path).handle(
        AttendRequest(
            question="Status DSP-2026-001 CPF 390.533.447-05 email marina.lopes@exemplo.test",
            user_id="att_lia",
        )
    )
    assert "390.533.447-05" not in resp.log_line
    assert "marina.lopes@exemplo.test" not in resp.log_line
    assert "390.533.447-05" not in resp.answer


def test_evals_and_uat_pass(db_path):
    evals = run_evals(db_path)
    uat = run_uat(db_path)
    assert evals["verdict"] == "GO", evals
    assert uat["verdict"] == "SIGNED", uat
