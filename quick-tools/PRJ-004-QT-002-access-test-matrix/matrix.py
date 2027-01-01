"""Roda a matriz de quem ve o que."""

from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SHARING = HERE.parent / "PRJ-004-QT-001-sharing-visibility"
sys.path.insert(0, str(SHARING))

import sharing  # noqa: E402


def run_matrix(cases_path: Path | None = None) -> dict:
    cases = json.loads((cases_path or (HERE / "cases.json")).read_text(encoding="utf-8"))
    conn = sharing.connect()
    results = []
    for case in cases:
        rec = sharing.get_customer(conn, case["user_id"], case["customer_id"])
        visible = rec is not None
        ok = visible is case["expect_visible"]
        if rec:
            for field in case.get("forbidden_fields", []):
                ok = ok and field not in rec
            for field in case.get("required_fields", []):
                ok = ok and field in rec
        results.append({"case": case, "ok": ok, "visible": visible})
    conn.close()
    passed = sum(1 for r in results if r["ok"])
    return {"passed": passed, "total": len(results), "results": results}
