"""Consulta GraphQL minima: o cliente pede so os campos que quer."""

from __future__ import annotations

import re


def execute(query: str, profile: dict) -> dict:
    fields = re.findall(r"[a-z_]+", query)
    selected = [f for f in fields if f in profile and f not in {"query", "profile"}]
    return {field: profile[field] for field in selected}
