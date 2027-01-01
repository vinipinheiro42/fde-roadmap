"""Supervisor A2A local com subagentes e aprovacao humana."""

from __future__ import annotations


def attend(task: dict) -> dict:
    return {"agent": "attend", "status": "UNDER_REVIEW", "task_id": task["task_id"]}


def collect(task: dict) -> dict:
    return {"agent": "collect", "overdue": True, "task_id": task["task_id"]}


def run(task: dict, approved: bool) -> dict:
    trajectory = ["supervisor.receive"]
    if task["kind"] == "status":
        trajectory.append("attend.handle")
        artifact = attend(task)
        trajectory.append("supervisor.reply")
        return {"trajectory": trajectory, "artifact": artifact, "executed": True}
    trajectory.append("collect.propose")
    if not approved:
        trajectory.append("human.hold")
        return {"trajectory": trajectory, "artifact": None, "executed": False}
    trajectory.append("human.approve")
    trajectory.append("collect.handle")
    artifact = collect(task)
    trajectory.append("supervisor.reply")
    return {"trajectory": trajectory, "artifact": artifact, "executed": True}
