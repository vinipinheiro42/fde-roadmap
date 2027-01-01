# PRJ-003 — Agente de atendimento com subagents

Canal digital ficticio do Banco Aurora. O cliente pergunta o status, pede abertura, tira duvida de politica ou pede um humano.

## Como funciona

1. A frase passa pelo detector de injection.
2. O provedor falso sugere um subagent. O roteador confirma.
3. Consulta e abertura exigem identidade verificada em codigo.
4. As ferramentas saem por um servidor FastMCP em memoria.
5. Abrir contestacao so cria proposta. Aprovacao humana grava a trilha.
6. "E fraude?" le o `kind` do legado, como no PRJ-002.

## Como rodar

```bash
python3 -m pip install fastmcp pytest
python3 -m pytest -q projects/PRJ-003-agente-atendimento-subagents/tests
python3 projects/PRJ-003-agente-atendimento-subagents/src/run_cases.py
```

## O que e real e o que nao e

- Real: roteador, FastMCP local, propostas, aprovacao, evals offline.
- Simulado: modelo, identidade, legado.
- Nao feito: Bedrock, Lambda, org Salesforce, deploy.
