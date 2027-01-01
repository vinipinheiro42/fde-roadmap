# PRJ-003-QT-001 — Servidor FastMCP de atendimento

Expoe leitura de contestacao, transacoes, checagem de fraude e proposta de abertura.

## Como funciona

`build_server` registra quatro tools no FastMCP. A tool de abertura grava proposta e devolve `executed: false`.

## Como rodar

```bash
python3 -m pip install fastmcp pytest
python3 -m pytest -v
```

Outro uso: o mesmo servidor pode atender um cliente MCP local, sem o agente.
