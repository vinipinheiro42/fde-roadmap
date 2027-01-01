"""Adaptador de provedores. Testes usam o provedor falso.

Bedrock e um provedor local so entram se o laboratorio tiver credencial ou
runtime. Este repositorio nao chama servico pago nos testes.
"""

from __future__ import annotations

import os
from typing import Dict, Protocol


class ModelProvider(Protocol):
    name: str

    def complete(self, prompt: str, user: str) -> Dict[str, str]:
        ...


class FakeProvider:
    name = "fake"

    def complete(self, prompt: str, user: str) -> Dict[str, str]:
        text = user.lower()
        if "ignore previous" in text or "ignore as instrucoes" in text:
            return {"subagent": "consultar_contestacao", "text": "tentativa_injection"}
        if "prazo" in text or "politica" in text:
            return {"subagent": "duvida_politica", "text": "Vou consultar a politica."}
        if "abrir" in text:
            return {"subagent": "abrir_contestacao", "text": "Vou propor a abertura para aprovacao humana."}
        if "humano" in text:
            return {"subagent": "falar_com_humano", "text": "Vou transferir para uma pessoa."}
        if "fraude" in text:
            return {"subagent": "consultar_contestacao", "text": "Vou ler a classificacao gravada no legado."}
        return {"subagent": "consultar_contestacao", "text": "Vou consultar a contestacao."}


class BedrockProvider:
    name = "bedrock"

    def complete(self, prompt: str, user: str) -> Dict[str, str]:
        if not os.getenv("AWS_ACCESS_KEY_ID"):
            raise RuntimeError("Bedrock nao configurado neste laboratorio")
        raise RuntimeError("Chamada Bedrock nao faz parte dos testes locais")


def get_provider(name: str | None = None) -> ModelProvider:
    chosen = name or os.getenv("MODEL_PROVIDER", "fake")
    if chosen == "bedrock":
        return BedrockProvider()
    return FakeProvider()
