# PRJ-005 — Fraude e eventos assincronos

Fintech ficticia Aurora Pay. Eventos duplicados nao geram efeito duplicado. O fluxo so prepara o dossie. Qualquer acao espera aprovacao humana.

## Como funciona

1. O log local recebe eventos, inclusive repetidos.
2. O consumidor ignora `event_id` ja visto e manda erro para DLQ.
3. O escore Beta-Binomial ordena lojistas.
4. O worker aceita com 202 e grava o caso.
5. A trilha de aprovacao registra a proposta.

Kafka, SQS, Lambda, DynamoDB e Bedrock nao foram executados. A receita AWS esta em `providers/aws/PRJ-005-QT-005-PRV-AWS/`.

## Como rodar

```bash
python3 -m pytest -q quick-tools/PRJ-005-QT-001-idempotent-event-log
python3 -m pytest -q quick-tools/PRJ-005-QT-002-async-worker
python3 -m pytest -q quick-tools/PRJ-005-QT-003-bayes-priority
python3 -m pytest -q quick-tools/PRJ-005-QT-004-local-case-store
python3 -m pytest -q projects/PRJ-005-fraude-eventos-assincronos/tests
```
