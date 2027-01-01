# PRJ-043 — RAG hibrido

Busca na politica sintetica com BM25 e embedding local `all-MiniLM-L6-v2`. O rerank soma os dois scores.

A tool FastMCP `search_policy` devolve o trecho. O eval de groundedness exige que as palavras da resposta estejam nas fontes.

`src/recall.py` compara Recall@k do bag-of-words antigo com o embedding neural. Os numeros ficam em `docs/recall.json`.
