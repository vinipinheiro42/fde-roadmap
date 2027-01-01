from router import Session, enforce_identity, route, verify_identity


def test_route_and_identity_gate():
    assert route("quero abrir uma contestacao") == "abrir_contestacao"
    assert route("qual o prazo?") == "duvida_politica"
    assert route("qual o prazo para abrir contestacao?") == "duvida_politica"
    session = Session("s1")
    assert enforce_identity(session, "consultar_contestacao") == "identidade_nao_verificada"
    assert verify_identity(session, "AUR-C001", "7766", {"AUR-C001": "7766"}) is True
    assert enforce_identity(session, "consultar_contestacao") is None
    assert verify_identity(session, "AUR-C001", "0000", {"AUR-C001": "7766"}) is False
