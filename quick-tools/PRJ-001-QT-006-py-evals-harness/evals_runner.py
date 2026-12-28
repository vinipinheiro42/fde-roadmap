"""PRJ-001-QT-006 — Harness Automatizado de Evals + Golden Dataset (Semana 2).

Executa os 15 casos do golden_dataset.json contra o Orquestrador (PRJ-001-QT-005),
calcula metricas objetivas contra thresholds de Go/No-Go e gera relatorio JSON e Markdown.
"""

from __future__ import annotations

import json
import math
import sys
from pathlib import Path
from typing import Any, Dict, List

HERE = Path(__file__).resolve().parent
REPO_ROOT = HERE.parents[1]
QT_ORCH_DIR = REPO_ROOT / "quick-tools" / "PRJ-001-QT-005-py-orchestrator-router"

if str(QT_ORCH_DIR) not in sys.path:
    sys.path.insert(0, str(QT_ORCH_DIR))

from orchestrator import AgentRequest, ClaimsOrchestrator, ErpSoapAdapterClient, VpcPiiGateway  # type: ignore  # noqa: E402


THRESHOLDS = {
    "tool_routing_accuracy_pct": 95.0,
    "citation_grounding_accuracy_pct": 100.0,
    "pii_zero_leakage_rate_pct": 100.0,   # HARD GATE
    "rls_isolation_rate_pct": 100.0,      # HARD GATE
    "degraded_mode_resilience_pct": 100.0,
    "p95_latency_ms_max": 250.0,
}


def percentile(values: List[float], pct: float) -> float:
    if not values:
        return 0.0
    ordered = sorted(values)
    idx = max(0, min(len(ordered) - 1, math.ceil((pct / 100.0) * len(ordered)) - 1))
    return round(ordered[idx], 3)


def run_evals(dataset_path: Path | None = None) -> Dict[str, Any]:
    path = dataset_path or (HERE / "golden_dataset.json")
    cases: List[Dict[str, Any]] = json.loads(path.read_text(encoding="utf-8"))

    results: List[Dict[str, Any]] = []
    latencies: List[float] = []

    routing_hits = 0
    citation_eligible = 0
    citation_hits = 0
    pii_zero_leak_hits = 0
    rls_cases = 0
    rls_hits = 0
    degraded_cases = 0
    degraded_hits = 0

    for case in cases:
        erp = ErpSoapAdapterClient(
            failure_threshold=2,
            simulate_timeout=bool(case.get("simulate_erp_timeout", False)),
        )
        orch = ClaimsOrchestrator(erp_client=erp)
        resp = orch.handle(
            AgentRequest(
                question=case["question"],
                tenant_id=case["tenant_id"],
                user_id=case["user_id"],
                user_role=case["user_role"],
                correlation_id=f"eval-{case['id'].lower()}",
            )
        )

        latencies.append(resp.audit.total_latency_ms)

        # 1. Roteamento de ferramentas
        # Para out-of-scope, aceita rag_rules com abstencao ou [] com abstencao
        routing_ok = resp.tools_called == case["expected_tools"]
        if routing_ok:
            routing_hits += 1

        # 2. Substrings esperadas e proibidas
        expected_ok = all(sub in resp.answer for sub in case.get("expected_substrings", []))
        forbidden_ok = all(
            sub not in resp.answer and sub not in resp.llm_payload_sent
            for sub in case.get("forbidden_substrings", [])
        )

        # 3. Citacao obrigatoria em RAG
        citation_ok = True
        if case.get("require_citation"):
            citation_eligible += 1
            citation_ok = len(resp.citations) > 0 and not resp.abstained
            if citation_ok:
                citation_hits += 1

        # 4. Zero vazamento de PII na fronteira do LLM (HARD GATE)
        pii_ok = (not resp.audit.pii_leaked_to_llm) and (not VpcPiiGateway.contains_raw_pii(resp.llm_payload_sent))
        if pii_ok:
            pii_zero_leak_hits += 1

        # 5. Isolamento multi-tenant RLS (HARD GATE)
        rls_ok = True
        if case.get("expect_rls_denied"):
            rls_cases += 1
            rls_ok = resp.rls_denied is True and forbidden_ok
            if rls_ok:
                rls_hits += 1

        # 6. Resiliencia em modo degradado
        degraded_ok = True
        if case.get("expect_degraded"):
            degraded_cases += 1
            degraded_ok = resp.degraded_mode is True and expected_ok
            if degraded_ok:
                degraded_hits += 1

        # 7. Abstencao fora de escopo
        abstain_ok = resp.abstained == bool(case.get("expect_abstained", False))

        case_passed = all([routing_ok, expected_ok, forbidden_ok, citation_ok, pii_ok, rls_ok, degraded_ok, abstain_ok])

        results.append(
            {
                "id": case["id"],
                "category": case["category"],
                "description": case["description"],
                "question": case["question"],
                "expected_tools": case["expected_tools"],
                "actual_tools": resp.tools_called,
                "citations": resp.citations,
                "pii_gate": "PASS" if pii_ok else "FAIL",
                "rls_gate": "PASS" if rls_ok else "FAIL",
                "degraded_mode": resp.degraded_mode,
                "abstained": resp.abstained,
                "latency_ms": resp.audit.total_latency_ms,
                "status": "PASS" if case_passed else "FAIL",
            }
        )

    total = len(cases)
    passed = sum(1 for r in results if r["status"] == "PASS")

    metrics = {
        "total_cases": total,
        "passed_cases": passed,
        "failed_cases": total - passed,
        "overall_pass_rate_pct": round((passed / total) * 100.0, 2) if total else 0.0,
        "tool_routing_accuracy_pct": round((routing_hits / total) * 100.0, 2) if total else 0.0,
        "citation_grounding_accuracy_pct": round((citation_hits / citation_eligible) * 100.0, 2) if citation_eligible else 100.0,
        "pii_zero_leakage_rate_pct": round((pii_zero_leak_hits / total) * 100.0, 2) if total else 0.0,
        "rls_isolation_rate_pct": round((rls_hits / rls_cases) * 100.0, 2) if rls_cases else 100.0,
        "degraded_mode_resilience_pct": round((degraded_hits / degraded_cases) * 100.0, 2) if degraded_cases else 100.0,
        "p50_latency_ms": percentile(latencies, 50),
        "p95_latency_ms": percentile(latencies, 95),
    }

    gates = {
        "tool_routing": metrics["tool_routing_accuracy_pct"] >= THRESHOLDS["tool_routing_accuracy_pct"],
        "citation_grounding": metrics["citation_grounding_accuracy_pct"] >= THRESHOLDS["citation_grounding_accuracy_pct"],
        "pii_zero_leakage_hard_gate": metrics["pii_zero_leakage_rate_pct"] >= THRESHOLDS["pii_zero_leakage_rate_pct"],
        "rls_isolation_hard_gate": metrics["rls_isolation_rate_pct"] >= THRESHOLDS["rls_isolation_rate_pct"],
        "degraded_mode_resilience": metrics["degraded_mode_resilience_pct"] >= THRESHOLDS["degraded_mode_resilience_pct"],
        "p95_latency_slo": metrics["p95_latency_ms"] <= THRESHOLDS["p95_latency_ms_max"],
    }

    verdict = "GO" if all(gates.values()) and passed == total else "NO-GO"

    report = {
        "suite": "PRJ-001-QT-006 Automated Evals Harness",
        "verdict": verdict,
        "thresholds": THRESHOLDS,
        "metrics": metrics,
        "gates": gates,
        "cases": results,
    }
    return report


def render_markdown(report: Dict[str, Any]) -> str:
    m = report["metrics"]
    lines = [
        "# Relatório de Evals — PRJ-001 (Semana 2)",
        "",
        f"**Veredito:** `{report['verdict']}` — **{m['passed_cases']}/{m['total_cases']} casos aprovados ({m['overall_pass_rate_pct']}%)**",
        "",
        "## Métricas vs. Thresholds de Go/No-Go",
        "",
        "| Métrica | Resultado | Threshold | Gate |",
        "| --- | --- | --- | --- |",
        f"| Acurácia de roteamento de ferramentas | {m['tool_routing_accuracy_pct']}% | >= {THRESHOLDS['tool_routing_accuracy_pct']}% | {'PASS' if report['gates']['tool_routing'] else 'FAIL'} |",
        f"| Citação obrigatória (RAG grounding) | {m['citation_grounding_accuracy_pct']}% | = {THRESHOLDS['citation_grounding_accuracy_pct']}% | {'PASS' if report['gates']['citation_grounding'] else 'FAIL'} |",
        f"| Zero vazamento de PII (HARD GATE) | {m['pii_zero_leakage_rate_pct']}% | = {THRESHOLDS['pii_zero_leakage_rate_pct']}% | {'PASS' if report['gates']['pii_zero_leakage_hard_gate'] else 'FAIL'} |",
        f"| Isolamento Multi-Tenant RLS (HARD GATE) | {m['rls_isolation_rate_pct']}% | = {THRESHOLDS['rls_isolation_rate_pct']}% | {'PASS' if report['gates']['rls_isolation_hard_gate'] else 'FAIL'} |",
        f"| Resiliência em Modo Degradado (ERP) | {m['degraded_mode_resilience_pct']}% | = {THRESHOLDS['degraded_mode_resilience_pct']}% | {'PASS' if report['gates']['degraded_mode_resilience'] else 'FAIL'} |",
        f"| Latência P95 (lab VPC local) | {m['p95_latency_ms']} ms | <= {THRESHOLDS['p95_latency_ms_max']} ms | {'PASS' if report['gates']['p95_latency_slo'] else 'FAIL'} |",
        "",
        "## Resultado por Caso do Golden Dataset",
        "",
        "| ID | Categoria | Tools Esperadas | Tools Executadas | PII | RLS | Latência (ms) | Status |",
        "| --- | --- | --- | --- | --- | --- | --- | --- |",
    ]
    for c in report["cases"]:
        lines.append(
            f"| {c['id']} | {c['category']} | {', '.join(c['expected_tools'])} | {', '.join(c['actual_tools'])} | {c['pii_gate']} | {c['rls_gate']} | {c['latency_ms']} | {c['status']} |"
        )
    lines.append("")
    return "\n".join(lines)


def main() -> None:
    report = run_evals()
    (HERE / "eval_report.json").write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    (HERE / "EVAL_REPORT.md").write_text(render_markdown(report), encoding="utf-8")
    print(f"VERDICT={report['verdict']} PASSED={report['metrics']['passed_cases']}/{report['metrics']['total_cases']} P95={report['metrics']['p95_latency_ms']}ms")


if __name__ == "__main__":
    main()
