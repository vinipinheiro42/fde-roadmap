from src.voice_agent import reply, turn


def test_dispute_intent_and_card_redaction():
    result = reply("quero contestar o cartao 4111 1111 1111 1111")
    assert result["intent"] == "contestacao"
    assert "4111" not in result["transcript"]
    assert result["handoff"] is False


def test_unknown_goes_to_human():
    result = reply("preciso falar com alguem")
    assert result["intent"] == "humano"
    assert result["handoff"] is True


def test_barge_in_and_silence():
    assert turn("quero contestar", speaking=True)["action"] == "barge_in"
    assert turn("   ", speaking=False)["action"] == "silence"
