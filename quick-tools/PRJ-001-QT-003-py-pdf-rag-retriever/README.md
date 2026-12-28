# PRJ-001-QT-003 — Retriever Python RAG de regras estaduais

**Projeto:** `PRJ-001` (Seguradora — Last-Mile Integration) · **Semana 1:** Conectar sem migrar · **Tópico:** Last-Mile Integration

## O que resolve

`PDFs de regras por estado | texto não estruturado → RAG | trecho + citação`

As regras regulatórias por estado estão soltas em documentos. Este pipeline:

- **Ingestão e chunking por artigo:** cada `## Art. X.Y - Título (Pagina N)` vira um chunk com metadados de estado, versão, artigo e página.
- **Retriever híbrido** em Python puro: BM25 + similaridade de cosseno TF-IDF, com **filtro por estado** (SP, RJ, MG).
- **Citação obrigatória** no formato `[Regra SP · Art. 4.2 · v2026.1]`.
- **Abstenção:** se nenhum trecho passa do score mínimo, responde `abstained: true` em vez de inventar regra.

Os documentos em `rules_docs/` são sintéticos e representam o texto extraído dos PDFs.

## Arquivos

| Arquivo | Conteúdo |
| --- | --- |
| `rag_pipeline.py` | Parser/chunker por artigo e `HybridRuleRetriever` |
| `rules_docs/SP.md`, `rules_docs/RJ.md`, `rules_docs/MG.md` | Regras estaduais sintéticas |
| `test_rag_retriever.py` | 4 testes: chunking com metadados, citação exata SP, isolamento RJ × MG, abstenção fora de escopo |

## Testes

```bash
pytest -v
```
