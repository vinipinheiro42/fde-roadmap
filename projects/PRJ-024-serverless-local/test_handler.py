from handler import handler


def test_handler_accepts_case_and_rejects_missing_id():
    ok = handler({"case_id": "DSP-001"})
    assert ok["statusCode"] == 200
    assert ok["body"]["status"] == "recebida"
    assert handler({})["statusCode"] == 400
