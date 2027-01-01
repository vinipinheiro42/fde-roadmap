from providers import BedrockProvider, FakeProvider, get_provider


def test_fake_provider_routes_without_network():
    fake = FakeProvider()
    assert fake.complete("", "quero abrir contestacao")["subagent"] == "abrir_contestacao"
    assert get_provider("fake").name == "fake"


def test_bedrock_refuses_without_credentials(monkeypatch):
    monkeypatch.delenv("AWS_ACCESS_KEY_ID", raising=False)
    try:
        BedrockProvider().complete("p", "u")
        assert False, "should refuse"
    except RuntimeError as exc:
        assert "nao configurado" in str(exc)
