# PRJ-048 — Serverless no LocalStack

Terraform criou DynamoDB, SQS, DLQ, role e Lambda no LocalStack.

- A segunda chamada com a mesma `idempotency_key` devolve `replayed: true`.
- Pedido sem chave vai para a DLQ.
- API Gateway `POST /events` invocou a Lambda e devolveu 200.

Nao e uma conta AWS. O LocalStack precisa do socket do Docker para subir a Lambda.
