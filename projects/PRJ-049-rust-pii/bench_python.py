"""Mesma redacao em Python, so para comparar o tempo nesta maquina."""

from __future__ import annotations

import re
import time

CARD = re.compile(r"\b(?:\d[ -]*?){13,19}\b")
SAMPLE = "cliente cartao 4111 1111 1111 1111 pedido 42\n"
BLOB = SAMPLE * 20_000


def main() -> None:
    started = time.perf_counter()
    result = CARD.sub("[cartao]", BLOB)
    elapsed_ms = (time.perf_counter() - started) * 1000
    if result.count("[cartao]") != 20_000:
        raise SystemExit("benchmark count")
    print(f"python_pii_ok {elapsed_ms:.3f}")


if __name__ == "__main__":
    main()
