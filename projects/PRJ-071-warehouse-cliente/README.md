# PRJ-071 — Warehouse do cliente

Contratos sinteticos de um credor ficticio.

- Relatorio de completude do campo `amount`.
- Dicionario de dados em `docs/dictionary.md`.
- Safras com censura quando `months_observed < 6`.
- SQL escrito para rodar no DuckDB e permanecer compativel com Snowflake. Snowflake nao foi usado.
- Um evento do Redpanda local entra numa tabela DuckDB.

Os numeros ficam em `docs/metrics.json`.
