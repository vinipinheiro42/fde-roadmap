from identity import issue_token, read_token, verify_customer


def test_jwt_roundtrip_and_customer_check():
    token = issue_token("mgr_ana", "portfolio_manager")
    payload = read_token(token)
    assert payload["sub"] == "mgr_ana"
    assert verify_customer("AUR-C001", "7766") is True
    assert verify_customer("AUR-C001", "0000") is False
