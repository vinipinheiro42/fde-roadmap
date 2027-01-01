# PRJ-017 — Streaming N4

Eventos sinteticos de contestacao.

- O broker local foi Redpanda, com API Kafka.
- A carga analitica foi DuckDB, no lugar de Snowflake.
- Evento repetido entra uma vez na tabela de staging.
- Mensagem invalida, inclusive valor negativo, vai para um arquivo de dead letter.
- `lag` mede mensagens produzidas menos consumidas.
- `merge_fact` copia o staging para uma tabela de fato. Isso simula o MERGE de um warehouse. Snowflake nao foi usado.

## Como rodar

```bash
cd projects/PRJ-017-streaming
PYTHONPATH=. python3 -m pytest -q
```
