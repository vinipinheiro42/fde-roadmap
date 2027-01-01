"""A2A local: Agent Card, tarefa e artefato. Nao usa a2a-sdk."""

from __future__ import annotations

CARDS = {
    "attend": {"name": "attend", "skills": ["status"]},
    "collect": {"name": "collect", "skills": ["overdue"]},
}


def send_task(agent: str, task: dict) -> dict:
    if agent not in CARDS:
        raise KeyError(agent)
    if agent == "attend":
        artifact = {"status": "UNDER_REVIEW", "customer_id": task["customer_id"]}
    else:
        artifact = {"overdue": True, "customer_id": task["customer_id"]}
    return {"agent": agent, "task_id": task["task_id"], "artifact": artifact, "card": CARDS[agent]}
