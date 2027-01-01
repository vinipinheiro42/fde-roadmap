"""Registro simples de agentes e ferramentas."""

from __future__ import annotations

REGISTRY = {
    "attend": {"protocol": "a2a", "tools": ["get_dispute_status"]},
    "collect": {"protocol": "a2a", "tools": ["list_overdue"]},
    "mcp-attend": {"protocol": "mcp", "tools": ["get_dispute_status", "propose_open_dispute"]},
}


def get(name: str) -> dict:
    return REGISTRY[name]


def allowed(agent: str, tool: str) -> bool:
    return tool in REGISTRY[agent]["tools"]
