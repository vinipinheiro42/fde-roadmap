"""Classifica a contestacao a partir do kind gravado no legado.

Nao ha modelo de fraude neste projeto. A resposta so repete o que o sistema
de contestacoes ja registrou. P4 trata escore e eventos de fraude.
"""

from __future__ import annotations

from typing import Optional


def classify_fraud(kind: Optional[str]) -> dict:
    if not kind:
        return {
            "known": False,
            "is_fraud": None,
            "label": "sem_classificacao",
            "message": "Nao ha classificacao de fraude gravada para este caso.",
        }
    if kind == "FRAUD_UNAUTHORIZED":
        return {
            "known": True,
            "is_fraud": True,
            "label": "FRAUD_UNAUTHORIZED",
            "message": "O legado classifica o caso como compra nao reconhecida (suspeita de fraude).",
        }
    if kind == "COMMERCIAL":
        return {
            "known": True,
            "is_fraud": False,
            "label": "COMMERCIAL",
            "message": "O legado classifica o caso como contestacao comercial, nao como fraude.",
        }
    return {
        "known": False,
        "is_fraud": None,
        "label": kind,
        "message": f"Classificacao desconhecida no legado: {kind}.",
    }
