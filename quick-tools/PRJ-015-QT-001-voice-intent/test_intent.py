from intent import intent


def test_intent_routes_dispute_balance_and_human():
    assert intent("quero contestar") == "contestacao"
    assert intent("qual o saldo") == "saldo"
    assert intent("oi") == "humano"
