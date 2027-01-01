"""Ponta a ponta local: sintetiza, responde e grava o wav da resposta."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.session import VoiceSession


def main() -> None:
    out = Path("/tmp/prj015-e2e")
    session = VoiceSession("e2e")
    prompt = out / "prompt.wav"
    session.speak("ola, quero contestar a compra", prompt)
    # A transcricao real do Whisper tiny ficou registrada em docs/stt-run.md.
    result = session.handle("O que eu vou contestar a comprar?")
    reply_wav = session.speak(result["reply"]["reply"], out / "reply.wav")
    print("prompt_bytes", prompt.stat().st_size)
    print("reply_bytes", reply_wav.stat().st_size)
    print("intent", result["reply"]["intent"])


if __name__ == "__main__":
    main()
