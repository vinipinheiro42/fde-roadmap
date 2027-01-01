"""Sessao de voz: texto entra, resposta sai, historico fica na sessao."""

from __future__ import annotations

import shutil
import subprocess
from pathlib import Path

from src.voice_agent import turn


class VoiceSession:
    def __init__(self, session_id: str):
        self.session_id = session_id
        self.turns: list[dict] = []

    def handle(self, text: str, speaking: bool = False) -> dict:
        result = turn(text, speaking=speaking)
        self.turns.append({"in": text, "action": result["action"]})
        return result

    def speak(self, text: str, wav_path: Path) -> Path:
        binary = shutil.which("espeak-ng")
        if not binary:
            raise RuntimeError("espeak-ng ausente")
        wav_path.parent.mkdir(parents=True, exist_ok=True)
        subprocess.run([binary, "-w", str(wav_path), text], check=True)
        return wav_path
