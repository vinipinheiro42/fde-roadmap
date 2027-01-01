# PRJ-050 — dbt com DuckDB

Pipeline local que simula um warehouse. Snowflake nao foi usado.

- seed `dispute_events` com tres casos sinteticos
- staging e mart por status
- testes dbt de unicidade, nao nulo e status aceito

O mart desta execucao esta em `docs/mart.md`.

## Como rodar

```bash
cd projects/PRJ-050-dbt-duckdb
dbt seed --profiles-dir .
dbt run --profiles-dir .
dbt test --profiles-dir .
```
