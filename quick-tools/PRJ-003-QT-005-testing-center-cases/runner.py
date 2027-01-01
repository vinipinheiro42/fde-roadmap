"""Le casos no formato frase / subagent / actions / resposta e compara com a execucao."""

from __future__ import annotations

from pathlib import Path
from typing import Any, Callable, Dict, List


def load_cases(path: Path) -> List[Dict[str, Any]]:
    cases: List[Dict[str, Any]] = []
    current: Dict[str, Any] | None = None
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.rstrip()
        if line.startswith("- id:"):
            if current:
                cases.append(current)
            current = {"id": line.split(":", 1)[1].strip()}
        elif current is not None and ":" in line:
            key, _, value = line.strip().partition(":")
            value = value.strip().strip('"')
            if value.startswith("[") and value.endswith("]"):
                inner = value[1:-1].strip()
                current[key] = [p.strip() for p in inner.split(",") if p.strip()]
            else:
                current[key] = value
    if current:
        cases.append(current)
    return cases


def run_cases(cases: List[Dict[str, Any]], handle: Callable[[str], Dict[str, Any]]) -> Dict[str, Any]:
    results = []
    for case in cases:
        got = handle(case["utterance"])
        ok = (
            got.get("subagent") == case["expected_subagent"]
            and got.get("actions") == case.get("expected_actions", [])
            and case["expected_contains"] in got.get("answer", "")
        )
        results.append({"id": case["id"], "ok": ok, "got": got})
    passed = sum(1 for r in results if r["ok"])
    return {"passed": passed, "total": len(results), "results": results}
