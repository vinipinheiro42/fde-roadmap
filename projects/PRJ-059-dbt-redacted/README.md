# PRJ-059 — Notas redigidas no dbt

O export le o DynamoDB do LocalStack e grava so as notas com `[cartao]` e sem `4111`. O dbt carrega esse seed no DuckDB e testa chave unica.

O teste `no_card_digits` falha se alguma nota ainda tiver `4111`.

O seed gerado nao entra no git. Snowflake nao foi usado.
