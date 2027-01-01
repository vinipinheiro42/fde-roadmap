# PRJ-002-QT-004 — Observabilidade e runbook de Day 2

Contadores locais de latencia, erro e modo degradado, com alertas simples, runbook e modelo de postmortem.

## Como funciona

`MetricsRegistry.observe` grava cada chamada. `snapshot` calcula taxa de erro, taxa degradada e P95. `alerts` dispara quando um limite e ultrapassado. Nada e enviado a um coletor externo.

## Como rodar

```bash
python3 -m pytest -v
```

Outro uso: o mesmo registro pode instrumentar outro orquestrador HTTP.
