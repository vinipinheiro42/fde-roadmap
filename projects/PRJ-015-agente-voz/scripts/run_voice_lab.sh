#!/usr/bin/env bash
set -euo pipefail
root="$(cd "$(dirname "$0")/.." && pwd)"
wav="${1:-/tmp/hello.wav}"
espeak-ng -w "$wav" "ola, quero contestar a compra"
python3 - "$wav" "$root" <<'PY'
import subprocess, sys, numpy as np
from faster_whisper import WhisperModel
wav, root = sys.argv[1], sys.argv[2]
sys.path.insert(0, root)
from src.voice_agent import reply
raw = subprocess.check_output(["ffmpeg","-nostdin","-loglevel","error","-i",wav,"-f","s16le","-ac","1","-ar","16000","-"])
audio = np.frombuffer(raw, np.int16).astype(np.float32) / 32768.0
model = WhisperModel("tiny", device="cpu", compute_type="int8")
segments, _ = model.transcribe(audio, language="pt")
text = " ".join(s.text.strip() for s in segments)
print("stt:", text)
print(reply(text))
PY
