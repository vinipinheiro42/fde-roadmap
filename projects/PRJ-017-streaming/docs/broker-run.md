# Broker local

Redpanda v24.2.7, API compativel com Kafka, subiu em `127.0.0.1:9092`.

Topico `dispute-events` recebeu tres mensagens, duas com `event_id` `e1`. O consumo devolveu as tres. A carga no DuckDB ficou com 2 linhas.

Isso nao e um cluster Kafka gerenciado e nao e Snowflake.
