# PRJ-024 — Funcao local no formato serverless

`handler(event)` recebe um caso sintetico e devolve status HTTP.

A mesma `idempotency_key` devolve a primeira resposta com `replayed: true`.

Nao houve deploy em Lambda, Cloud Functions ou Azure Functions. O tempo medido e o da chamada local.
