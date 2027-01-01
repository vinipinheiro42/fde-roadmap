# PRJ-006 — Perfil unificado no estilo Data 360

Varejo ficticio Serra Mercado. O mesmo cliente aparece em quatro fontes. O pipeline harmoniza, une pelo telefone e entrega uma visao ao agente.

Isto e simulacao local. Nao e Data 360, Snowflake nem Spark.

## Como rodar

```bash
python3 -m pip install duckdb pytest
python3 -m pytest -q quick-tools/PRJ-006-QT-001-ingest-harmonize
python3 -m pytest -q quick-tools/PRJ-006-QT-002-identity-resolution
python3 -m pytest -q quick-tools/PRJ-006-QT-003-unified-profile
python3 -m pytest -q quick-tools/PRJ-006-QT-004-access-filtered-retriever
python3 -m pytest -q quick-tools/PRJ-006-QT-005-pipeline-orchestrator
python3 -m pytest -q quick-tools/PRJ-006-QT-006-warehouse-adapter
python3 -m pytest -q quick-tools/PRJ-006-QT-007-graphql-profile
python3 -m pytest -q projects/PRJ-006-perfil-unificado/tests
```
