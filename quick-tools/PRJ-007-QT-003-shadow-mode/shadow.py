"""Compara agente e humano sem deixar o agente agir."""

from __future__ import annotations


def compare(agent_answer: str, human_answer: str) -> dict:
    return {
        "match": agent_answer.strip().lower() == human_answer.strip().lower(),
        "acted": False,
        "agent_answer": agent_answer,
        "human_answer": human_answer,
    }
