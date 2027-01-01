"""Compara Recall@k do bag-of-words com o embedding MiniLM."""

from __future__ import annotations

import json
from pathlib import Path

from rag import bag_score, docs, vector_score

ROOT = Path(__file__).resolve().parents[1]

CASES = [
    {"query": "qual o prazo da contestacao", "needle": "30 dias"},
    {"query": "falta documento", "needle": "WAITING_DOCS"},
    {"query": "compra nao reconhecida", "needle": "revisao humana"},
]


def recall_at(score_fn, k: int) -> float:
    documents = docs()
    hits = 0
    for case in CASES:
        scores = score_fn(case["query"], documents)
        ranked = [doc for _, doc in sorted(zip(scores, documents), reverse=True)]
        if any(case["needle"] in doc for doc in ranked[:k]):
            hits += 1
    return hits / len(CASES)


def main() -> dict:
    report = {
        "model": "sentence-transformers/all-MiniLM-L6-v2",
        "queries": len(CASES),
        "bag_recall_at_1": recall_at(bag_score, 1),
        "neural_recall_at_1": recall_at(vector_score, 1),
        "bag_recall_at_2": recall_at(bag_score, 2),
        "neural_recall_at_2": recall_at(vector_score, 2),
    }
    (ROOT / "docs").mkdir(exist_ok=True)
    (ROOT / "docs" / "recall.json").write_text(json.dumps(report, indent=2) + "\n")
    return report


if __name__ == "__main__":
    print(json.dumps(main(), indent=2))
