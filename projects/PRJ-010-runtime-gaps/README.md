# PRJ-010 — Fechamento de lacunas de runtime

Este projeto executa pecas que ainda estavam parciais ou abertas: PySpark local, DAG Airflow, GraphQL, consumidor Java, indice vetorial local, replay de trace, cache e baseline de negocio.

Nao ha cluster Spark, scheduler Airflow na web, nem modelo de linguagem real.

## Como rodar

```bash
python3 -m pytest -q quick-tools/PRJ-010-QT-001-spark-local
python3 -m pytest -q quick-tools/PRJ-010-QT-002-airflow-dag
python3 -m pytest -q quick-tools/PRJ-010-QT-003-graphql-server
(cd quick-tools/PRJ-010-QT-004-java-consumer && javac Consumer.java ConsumerTest.java && java ConsumerTest)
python3 -m pytest -q quick-tools/PRJ-010-QT-005-local-vector-index
python3 -m pytest -q quick-tools/PRJ-010-QT-006-trace-replay
python3 -m pytest -q quick-tools/PRJ-010-QT-007-inference-cache
python3 -m pytest -q quick-tools/PRJ-010-QT-008-business-baseline
```
