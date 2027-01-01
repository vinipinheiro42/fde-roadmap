# PRJ-047 — Consumidores .NET e Java no mesmo topico

ASP.NET minimal API e Spring Boot expoem `/health`. Os dois consomem `dispute-contract` no Redpanda.

O contrato exige `event_id` e `amount`. Mensagem sem `event_id` ou sem `amount` e ignorada. Id repetido entra uma vez. Os dois consumidores precisam aceitar `c1` e `c2`.

O broker e local. Nao e um cluster Kafka gerenciado.
