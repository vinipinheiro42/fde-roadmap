"""Baseline historico e grafico do engajamento sintetico."""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]


def run() -> dict:
    rng = np.random.default_rng(4)
    months = ["2026-07", "2026-08", "2026-09", "2026-10", "2026-11", "2026-12"]
    rates = [round(float(x), 3) for x in rng.normal(0.18, 0.01, len(months))]
    baseline = round(float(np.mean(rates)), 3)
    width = 360
    bars = []
    for index, rate in enumerate(rates):
        height = int(rate * 800)
        x = 20 + index * 55
        y = 160 - height
        bars.append(f'<rect x="{x}" y="{y}" width="36" height="{height}" fill="#245" />')
        bars.append(f'<text x="{x}" y="178" font-size="10">{months[index][5:]}</text>')
    svg = (
        '<svg xmlns="http://www.w3.org/2000/svg" width="360" height="190">'
        + "".join(bars)
        + "</svg>\n"
    )
    report = {"months": months, "rates": rates, "baseline": baseline, "client": "Horizonte Credito, ficticio"}
    (ROOT / "docs").mkdir(exist_ok=True)
    (ROOT / "docs" / "metrics.json").write_text(json.dumps(report, indent=2) + "\n")
    (ROOT / "docs" / "baseline.svg").write_text(svg)
    (ROOT / "docs" / "dashboard.html").write_text(
        "<!doctype html><html lang='pt-BR'><body>"
        "<h1>Resultado do engajamento</h1>"
        f"<p>Baseline de default: {baseline}</p>"
        + svg
        + "</body></html>\n"
    )
    return report


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
