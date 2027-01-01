"""Une registros pelo telefone. E-mail diferente nao impede a uniao se o telefone bate."""

from __future__ import annotations

from collections import defaultdict
from typing import Dict, List


def resolve(rows: List[dict]) -> Dict[str, List[dict]]:
    groups: Dict[str, List[dict]] = defaultdict(list)
    for row in rows:
        groups[row["phone"]].append(row)
    return dict(groups)


def quality(groups: Dict[str, List[dict]]) -> dict:
    merged = sum(1 for members in groups.values() if len(members) > 1)
    return {"profiles": len(groups), "merged_groups": merged}
