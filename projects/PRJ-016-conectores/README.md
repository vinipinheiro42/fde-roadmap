# PRJ-016 — Conectores .NET e Java (N3)

Dois conectores gravam o mesmo evento sintetico no Postgres local.

- Java 21: JDBC, pool pequeno de conexoes, chave de idempotencia e circuito que abre depois de 3 falhas.
- .NET 8: Npgsql com pool do driver e a mesma chave de idempotencia.

A segunda gravacao da mesma chave nao cria outra linha. `contract.json` exige uma linha para `evt-1`, `evt-dotnet` e `evt-shared`. Java e .NET gravam `evt-shared`. O contrato falha se aparecerem duas linhas. Nao ha banco de um banco real.

## Como rodar

Postgres local em `127.0.0.1:5432`, usuario `fde`, banco `sharing`.

```bash
bash projects/PRJ-016-conectores/scripts/run.sh
```
