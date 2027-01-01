# PRJ-026 — Fila SQS no LocalStack

O laboratorio publica tres mensagens, duas com o mesmo `event_id`. O consumidor aceita `e1` e `e2` e apaga as tres mensagens da fila.

Isso roda no LocalStack em `127.0.0.1:4566`. Nao e uma fila da AWS.
