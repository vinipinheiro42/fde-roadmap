"""Metricas locais de Day 2: latencia, erro e modo degradado.

Nao envia dados para um coletor externo. Os contadores ficam em memoria e
podem ser exportados em JSON para o laboratorio.
"""

from __future__ import annotations

import json
import time
from dataclasses import dataclass, field
from typing import Dict, List


@dataclass
class Sample:
    name: str
    latency_ms: float
    error: bool
    degraded: bool
    ts: float = field(default_factory=time.time)


class MetricsRegistry:
    def __init__(self) -> None:
        self.samples: List[Sample] = []

    def observe(self, name: str, latency_ms: float, error: bool = False, degraded: bool = False) -> None:
        self.samples.append(Sample(name=name, latency_ms=latency_ms, error=error, degraded=degraded))

    def snapshot(self) -> Dict[str, float]:
        total = len(self.samples)
        if total == 0:
            return {
                "requests": 0,
                "error_rate": 0.0,
                "degraded_rate": 0.0,
                "p95_latency_ms": 0.0,
            }
        latencies = sorted(s.latency_ms for s in self.samples)
        idx = max(0, min(total - 1, int(round(0.95 * (total - 1)))))
        errors = sum(1 for s in self.samples if s.error)
        degraded = sum(1 for s in self.samples if s.degraded)
        return {
            "requests": total,
            "error_rate": round(errors / total, 4),
            "degraded_rate": round(degraded / total, 4),
            "p95_latency_ms": round(latencies[idx], 3),
        }

    def alerts(self, error_rate_max: float = 0.2, degraded_rate_max: float = 0.3, p95_max_ms: float = 800.0) -> List[str]:
        snap = self.snapshot()
        fired: List[str] = []
        if snap["requests"] == 0:
            return fired
        if snap["error_rate"] > error_rate_max:
            fired.append("error_rate_high")
        if snap["degraded_rate"] > degraded_rate_max:
            fired.append("degraded_mode_high")
        if snap["p95_latency_ms"] > p95_max_ms:
            fired.append("p95_latency_high")
        return fired

    def to_json(self) -> str:
        return json.dumps({"metrics": self.snapshot(), "alerts": self.alerts()}, indent=2)
