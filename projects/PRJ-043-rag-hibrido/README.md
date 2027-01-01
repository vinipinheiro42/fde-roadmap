# PRJ-043 — RAG hibrido

Busca na politica sintetica com BM25 e vetor bag-of-words. O rerank soma os dois scores.

A tool FastMCP `search_policy` devolve o trecho. O eval de groundedness exige que as palavras da resposta estejam nas fontes.

O vetor nao e um modelo de embedding neural.
