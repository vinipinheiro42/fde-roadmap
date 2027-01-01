import handler as handler_module
from handler import handler


def test_handler_accepts_case_and_rejects_missing_id():
    ok = handler({"case_id": "DSP-001"})
    assert ok["statusCode"] == 200
    assert ok["body"]["status"] == "recebida"
    assert handler({})["statusCode"] == 400


def test_same_idempotency_key_replays():
    handler_module.SEEN.clear()
    first = handler({"case_id": "DSP-009", "idempotency_key": "k1"})
    second = handler({"case_id": "DSP-009", "idempotency_key": "k1"})
    assert first["replayed"] is False
    assert second["replayed"] is True
