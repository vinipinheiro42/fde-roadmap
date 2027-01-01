# PRJ-002-QT-005 — Empacotamento por cliente

Arquivos YAML de dois clientes ficticios e um leitor simples. Trocar de Banco Aurora para Cooperativa Serra Azul e so mudar o `client_id`.

## Como funciona

`load_client` le o YAML sem dependencia extra. O prefixo de identificador e o nome do legado mudam; o fluxo permanece.

## Como rodar

```bash
python3 -c "from pack import load_client; print(load_client('cooperativa-serra-azul'))"
python3 -m pytest -v
```

Outro uso: acrescentar um terceiro YAML em `clients/` sem alterar o orquestrador.
