"""Libera o deploy local so quando os evals do caso passam."""

from __future__ import annotations


def allow_deploy(eval_result: dict) -> dict:
    if eval_result.get("ok") is True and eval_result.get("passed") == eval_result.get("total"):
        return {"deploy": True, "reason": "evals_ok"}
    return {"deploy": False, "reason": "evals_failed"}
