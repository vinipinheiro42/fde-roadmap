"""Gera wav sintetico, transcreve com faster-whisper e mede WER."""

from __future__ import annotations

import json
import subprocess
import wave
from pathlib import Path

import numpy as np
from faster_whisper import WhisperModel

from wer import wer

ROOT = Path(__file__).resolve().parents[1]
PHRASES = [
    "ola, quero contestar a compra",
    "quero saber o saldo",
    "preciso de um atendente",
]


def load_audio(path: Path) -> np.ndarray:
    with wave.open(str(path)) as handle:
        rate = handle.getframerate()
        audio = np.frombuffer(handle.readframes(handle.getnframes()), dtype=np.int16).astype(np.float32) / 32768.0
    if rate == 16000:
        return audio
    new_len = int(len(audio) * 16000 / rate)
    old_x = np.linspace(0, 1, num=len(audio), endpoint=False)
    new_x = np.linspace(0, 1, num=new_len, endpoint=False)
    return np.interp(new_x, old_x, audio).astype(np.float32)


def transcribe(model: WhisperModel, audio: np.ndarray) -> str:
    segments, _ = model.transcribe(audio, language="pt", beam_size=5, vad_filter=False)
    return " ".join(segment.text.strip() for segment in segments).strip()


def main() -> dict:
    models = {
        "tiny": WhisperModel("tiny", device="cpu", compute_type="float32"),
        "medium": WhisperModel("medium", device="cpu", compute_type="float32"),
    }
    rows = []
    work = Path("/tmp/prj061")
    work.mkdir(exist_ok=True)
    for index, phrase in enumerate(PHRASES):
        wav = work / f"{index}.wav"
        subprocess.run(["espeak-ng", "-v", "pt-br", "-s", "120", "-w", str(wav), phrase], check=True)
        audio = load_audio(wav)
        item = {"reference": phrase}
        for name, model in models.items():
            hypothesis = transcribe(model, audio)
            item[name] = {"hypothesis": hypothesis, "wer": round(wer(phrase, hypothesis), 3)}
        rows.append(item)
    report = {
        "phrases": rows,
        "tiny_wer_mean": round(sum(row["tiny"]["wer"] for row in rows) / len(rows), 3),
        "medium_wer_mean": round(sum(row["medium"]["wer"] for row in rows) / len(rows), 3),
        "audio": "espeak-ng pt-br, velocidade 120, sintetico",
    }
    (ROOT / "docs").mkdir(exist_ok=True)
    (ROOT / "docs" / "wer.json").write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n")
    return report


if __name__ == "__main__":
    print(json.dumps(main(), indent=2, ensure_ascii=False))
