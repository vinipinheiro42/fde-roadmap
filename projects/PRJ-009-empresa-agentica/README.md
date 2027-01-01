# PRJ-009 — Empresa agentica capstone

Grupo ficticio Aurora. Um caso passa pelo agente de atendimento e pelo de cobranca via A2A local. A abertura continua pendente de aprovacao. O segundo cliente muda so a configuracao.

MCP continua para ferramenta. A2A fica para conversa entre agentes.

## Como rodar

```bash
python3 -m pytest -q quick-tools/PRJ-009-QT-001-a2a-local
python3 -m pytest -q quick-tools/PRJ-009-QT-002-agent-registry
python3 -m pytest -q quick-tools/PRJ-009-QT-003-multi-client-config
python3 -m pytest -q quick-tools/PRJ-009-QT-004-engagement-pack
python3 -m pytest -q projects/PRJ-009-empresa-agentica/tests
```

## Limites

- a2a-sdk, Kubernetes e org Salesforce nao foram usados.
- Os agentes devolvem artefato sintetico.
