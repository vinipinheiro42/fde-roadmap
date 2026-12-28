"""Parte B: Pipeline de Ingestao, Chunking por Artigo e Retriever Hibrido (RAG).

Texto nao estruturado (PDFs de regras estaduais) vai para RAG com metadados
de estado, versao e artigo, citacao obrigatoria e abstencao quando nao ha evidencia.
"""

from __future__ import annotations

import math
import re
import unicodedata
from collections import Counter
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Optional


@dataclass(frozen=True)
class RuleChunk:
    chunk_id: str
    state: str
    version: str
    article: str
    page: int
    title: str
    content: str

    def citation(self) -> str:
        return f"[Regra {self.state} · {self.article} · {self.version}]"


@dataclass(frozen=True)
class RetrievalHit:
    chunk: RuleChunk
    score: float
    citation: str


@dataclass(frozen=True)
class RetrievalResult:
    query: str
    state_filter: Optional[str]
    abstained: bool
    reason: Optional[str]
    hits: List[RetrievalHit]


STOPWORDS = {
    "a", "o", "e", "de", "do", "da", "dos", "das", "em", "no", "na", "nos", "nas",
    "para", "por", "com", "sem", "um", "uma", "que", "qual", "quais", "como", "se",
    "ao", "aos", "ate", "ou", "os", "as", "mais", "pode", "deve", "sao", "sobre",
}


def tokenize(text: str) -> List[str]:
    norm = unicodedata.normalize("NFKD", text.lower())
    ascii_text = "".join(ch for ch in norm if not unicodedata.combining(ch))
    tokens = re.findall(r"[a-z0-9_]+", ascii_text)
    return [t for t in tokens if len(t) > 1 and t not in STOPWORDS]


def parse_rule_document(text: str) -> List[RuleChunk]:
    """Faz chunking semantico por Artigo, preservando estado, versao e pagina."""
    version_match = re.search(r"Version:\s*(\S+)", text)
    state_match = re.search(r"State:\s*([A-Z]{2})", text)
    version = version_match.group(1) if version_match else "v1.0"
    state = state_match.group(1) if state_match else "BR"

    pattern = re.compile(
        r"##\s+(Art\.\s+\d+\.\d+)\s*-\s*([^\(\n]+?)\s*\(Pagina\s+(\d+)\)\s*\n(.*?)(?=\n##\s+|\Z)",
        re.DOTALL,
    )
    chunks: List[RuleChunk] = []
    for idx, match in enumerate(pattern.finditer(text), start=1):
        article = match.group(1).strip()
        title = match.group(2).strip()
        page = int(match.group(3))
        body = " ".join(match.group(4).strip().split())
        chunks.append(
            RuleChunk(
                chunk_id=f"{state}-{idx:02d}",
                state=state,
                version=version,
                article=article,
                page=page,
                title=title,
                content=body,
            )
        )
    return chunks


class HybridRuleRetriever:
    """Retriever BM25 + TF-IDF cosine em Python puro com filtro de estado e abstencao."""

    def __init__(self, chunks: List[RuleChunk], min_score: float = 0.25) -> None:
        self.chunks = chunks
        self.min_score = min_score
        self._doc_tokens: List[List[str]] = [
            tokenize(f"{c.title} {c.content} {c.article} {c.state}") for c in chunks
        ]
        self._doc_tf: List[Counter[str]] = [Counter(toks) for toks in self._doc_tokens]
        self._avg_len = (
            sum(len(t) for t in self._doc_tokens) / len(self._doc_tokens)
            if self._doc_tokens
            else 1.0
        )
        df: Counter[str] = Counter()
        for tf in self._doc_tf:
            for term in tf:
                df[term] += 1
        n = max(len(chunks), 1)
        self._idf: Dict[str, float] = {
            term: math.log((n + 1) / (freq + 1)) + 1.0 for term, freq in df.items()
        }

    @classmethod
    def from_directory(cls, docs_dir: Path, min_score: float = 0.25) -> "HybridRuleRetriever":
        chunks: List[RuleChunk] = []
        for path in sorted(docs_dir.glob("*.md")):
            chunks.extend(parse_rule_document(path.read_text(encoding="utf-8")))
        return cls(chunks=chunks, min_score=min_score)

    def _bm25_score(self, q_tokens: List[str], doc_idx: int, k1: float = 1.5, b: float = 0.75) -> float:
        tf = self._doc_tf[doc_idx]
        doc_len = len(self._doc_tokens[doc_idx]) or 1
        score = 0.0
        for term in q_tokens:
            if term not in tf:
                continue
            idf = self._idf.get(term, 0.0)
            freq = tf[term]
            denom = freq + k1 * (1 - b + b * (doc_len / self._avg_len))
            score += idf * ((freq * (k1 + 1)) / denom)
        return score

    def _cosine_tfidf(self, q_tokens: List[str], doc_idx: int) -> float:
        q_tf = Counter(q_tokens)
        d_tf = self._doc_tf[doc_idx]
        dot = 0.0
        q_norm = 0.0
        d_norm = 0.0
        for term, cnt in q_tf.items():
            w = cnt * self._idf.get(term, 0.0)
            q_norm += w * w
            if term in d_tf:
                dot += w * (d_tf[term] * self._idf.get(term, 0.0))
        for term, cnt in d_tf.items():
            w = cnt * self._idf.get(term, 0.0)
            d_norm += w * w
        if q_norm == 0.0 or d_norm == 0.0:
            return 0.0
        return dot / (math.sqrt(q_norm) * math.sqrt(d_norm))

    def search(self, query: str, state: Optional[str] = None, top_k: int = 2) -> RetrievalResult:
        q_tokens = tokenize(query)
        if not q_tokens:
            return RetrievalResult(query, state, True, "Consulta vazia", [])

        scored: List[RetrievalHit] = []
        for idx, chunk in enumerate(self.chunks):
            if state and chunk.state != state:
                continue
            bm25 = self._bm25_score(q_tokens, idx)
            cos = self._cosine_tfidf(q_tokens, idx)
            hybrid = 0.6 * cos + 0.4 * min(bm25 / 5.0, 1.0)
            if hybrid > 0:
                scored.append(
                    RetrievalHit(chunk=chunk, score=round(hybrid, 4), citation=chunk.citation())
                )

        scored.sort(key=lambda h: h.score, reverse=True)
        top_hits = [h for h in scored[:top_k] if h.score >= self.min_score]

        if not top_hits:
            return RetrievalResult(
                query=query,
                state_filter=state,
                abstained=True,
                reason="Nenhuma regra estadual com evidencia suficiente encontrada.",
                hits=[],
            )

        return RetrievalResult(
            query=query,
            state_filter=state,
            abstained=False,
            reason=None,
            hits=top_hits,
        )
