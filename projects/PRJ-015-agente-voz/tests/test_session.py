from pathlib import Path

from src.session import VoiceSession


def test_session_keeps_turns_and_writes_reply_wav(tmp_path: Path):
    session = VoiceSession("lab-1")
    first = session.handle("quero contestar a compra")
    second = session.handle("qual o saldo")
    assert first["reply"]["intent"] == "contestacao"
    assert second["reply"]["intent"] == "saldo"
    assert len(session.turns) == 2
    wav = session.speak(first["reply"]["reply"], tmp_path / "reply.wav")
    assert wav.stat().st_size > 1000
