"""Roteador de subagents com passo obrigatorio de identidade.

O modelo pode sugerir o subagent. O codigo recusa consulta de dado se a
identidade do cliente nao foi verificada nesta sessao.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, List, Optional


SUBAGENTS = (
    "consultar_contestacao",
    "abrir_contestacao",
    "duvida_politica",
    "falar_com_humano",
)


@dataclass
class Session:
    session_id: str
    verified_customer_id: Optional[str] = None
    history: List[str] = field(default_factory=list)


def verify_identity(session: Session, customer_id: str, last4: str, directory: Dict[str, str]) -> bool:
    expected = directory.get(customer_id)
    if expected and expected == last4:
        session.verified_customer_id = customer_id
        return True
    session.verified_customer_id = None
    return False


def route(utterance: str, suggested: Optional[str] = None) -> str:
    text = utterance.lower()
    if suggested in SUBAGENTS:
        chosen = suggested
    elif any(k in text for k in ("prazo", "documento", "politica", "política", "regra")):
        chosen = "duvida_politica"
    elif any(k in text for k in ("abrir", "nova contestacao", "nova contestação")):
        chosen = "abrir_contestacao"
    elif any(k in text for k in ("humano", "atendente humano", "pessoa")):
        chosen = "falar_com_humano"
    else:
        chosen = "consultar_contestacao"
    return chosen


def enforce_identity(session: Session, subagent: str) -> Optional[str]:
    if subagent in ("consultar_contestacao", "abrir_contestacao") and not session.verified_customer_id:
        return "identidade_nao_verificada"
    return None
