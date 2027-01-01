"""RAG hibrido de laboratorio: BM25, vetor bag-of-words e rerank."""

from __future__ import annotations

import math
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TOKEN = re.compile(r"[a-z0-9]+")


def docs() -> list[str]:
    lines = []
    for raw in (ROOT / "corpus" / "politica.md").read_text().splitlines():
        if ":" in raw:
            lines.append(raw.strip())
    return lines


def tokens(text: str) -> list[str]:
    return TOKEN.findall(text.lower())


def bm25(query: str, documents: list[str]) -> list[float]:
    tokenized = [tokens(doc) for doc in documents]
    avgdl = sum(len(doc) for doc in tokenized) / len(tokenized)
    scores = []
    for doc in tokenized:
        score = 0.0
        for term in tokens(query):
            df = sum(term in item for item in tokenized)
            idf = math.log(1 + (len(tokenized) - df + 0.5) / (df + 0.5))
            tf = doc.count(term)
            score += idf * (tf * 2.2) / (tf + 1.2 * (0.25 + 0.75 * len(doc) / avgdl))
        scores.append(score)
    return scores


_MODEL = None


def neural_vectors(texts: list[str]):
    global _MODEL
    if _MODEL is None:
        from sentence_transformers import SentenceTransformer

        _MODEL = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")
    return _MODEL.encode(texts, normalize_embeddings=True)


def vector_score(query: str, documents: list[str]) -> list[float]:
    vectors = neural_vectors([query, *documents])
    query_vec = vectors[0]
    return [float(query_vec @ doc_vec) for doc_vec in vectors[1:]]


def bag_score(query: str, documents: list[str]) -> list[float]:
    vocab = sorted({term for doc in documents + [query] for term in tokens(doc)})

    def vec(text: str) -> list[float]:
        bag = tokens(text)
        return [float(bag.count(term)) for term in vocab]

    q = vec(query)
    scores = []
    for doc in documents:
        d = vec(doc)
        dot = sum(a * b for a, b in zip(q, d))
        denom = math.sqrt(sum(a * a for a in q)) * math.sqrt(sum(b * b for b in d))
        scores.append(dot / denom if denom else 0.0)
    return scores


def search(query: str, k: int = 2) -> list[dict]:
    documents = docs()
    lexical = bm25(query, documents)
    dense = vector_score(query, documents)
    ranked = sorted(
        (
            {"text": doc, "score": 0.5 * lex + 0.5 * vec}
            for doc, lex, vec in zip(documents, lexical, dense)
        ),
        key=lambda item: item["score"],
        reverse=True,
    )
    return ranked[:k]


def answer(query: str) -> dict:
    hits = search(query)
    text = hits[0]["text"] if hits else ""
    return {"answer": text, "sources": [hit["text"] for hit in hits]}


def grounded(answer_text: str, sources: list[str]) -> bool:
    source_tokens = set(tokens(" ".join(sources)))
    answer_tokens = [term for term in tokens(answer_text) if len(term) > 3]
    return bool(answer_tokens) and all(term in source_tokens for term in answer_tokens)
