"""Redige o cartao no Rust e publica o evento no Redpanda."""

from __future__ import annotations

import json
import shutil
import subprocess
from pathlib import Path

BINARY = Path(__file__).resolve().parents[1] / "PRJ-049-rust-pii" / "target" / "release" / "prj049_pii"


def redact(text: str) -> str:
    result = subprocess.run([str(BINARY), "--stdin"], input=text, text=True, capture_output=True, check=True)
    return result.stdout


def docker() -> list[str]:
    if shutil.which("docker") and subprocess.run(["docker", "info"], capture_output=True).returncode == 0:
        return ["docker"]
    return ["sudo", "docker"]


def main() -> None:
    note = redact("cartao 4111 1111 1111 1111")
    if "4111" in note:
        raise SystemExit("card leaked")
    event = json.dumps({"event_id": "c9", "amount": 9, "note": note})
    subprocess.run(
        [*docker(), "exec", "-i", "redpanda", "rpk", "topic", "produce", "dispute-redacted"],
        input=event + "\n",
        text=True,
        check=True,
        stdout=subprocess.DEVNULL,
    )
    consumed = subprocess.run(
        [*docker(), "exec", "redpanda", "rpk", "topic", "consume", "dispute-redacted", "-n", "1", "-f", "%v"],
        text=True,
        capture_output=True,
        check=True,
    )
    body = consumed.stdout
    if "4111" in body or "[cartao]" not in body or "c9" not in body:
        raise SystemExit(body)
    print("redact_kafka_ok")


if __name__ == "__main__":
    main()
