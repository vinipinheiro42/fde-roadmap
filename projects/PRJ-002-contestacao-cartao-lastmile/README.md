# PRJ-002 — Contestacao de cartao: Last-Mile

Consulta local para o atendente de um banco emissor ficticio responder o status da contestacao, as compras visiveis, o trecho da politica e se o legado classificou o caso como fraude.

Cliente ficticio **Banco Aurora Cartoes**. Dados sinteticos. Nada aqui rodou em banco real.

## Demo

1. Gerar a massa e subir o laboratorio (`scripts/run_lab.sh`).
2. Perguntar o status de `DSP-2026-001`.
3. Perguntar se e fraude: o legado devolve `FRAUD_UNAUTHORIZED`.
4. Derrubar o simulador: a resposta avisa indisponibilidade e nao repete o status.
5. Rodar o UAT e ver o sign-off simulado.

## Problema e Delta

O atendente abre tres telas: legado SOAP de contestacoes, banco de transacoes e PDF da politica.

**Delta:** o atendente ainda abre tres telas para dizer o status da contestacao e se o legado classificou o caso como fraude.

A ponte nao migra o legado. Ela traduz SOAP para JSON, le transacoes com RLS e cita a politica.

## AS-IS → TO-BE

| Fonte | Hoje | Ponte |
| --- | --- | --- |
| Legado SOAP | tela propria | `PRJ-001-QT-001` com endpoint `/v1/disputes/{id}` |
| Transacoes | banco interno | SQL parametrizado + RLS por carteira |
| Politica | PDF | `PRJ-001-QT-003` com citacao e abstencao |
| Logs | texto cru | `PRJ-001-QT-004` / fronteira do `PRJ-001-QT-005` |

No TO-BE o atendente faz uma pergunta. O orquestrador junta as fontes. Se o legado cai, o status ao vivo some e a resposta diz isso.

## Como funciona

1. A pergunta passa pela redacao de PII.
2. O codigo extrai `DSP-...` e o cliente.
3. O adapter Go consulta o SOAP com timeout, retry e circuit breaker.
4. O repositorio SQL aplica o escopo do atendente lido no banco.
5. O retriever busca a politica `State: BR`.
6. A pergunta "e fraude?" le o campo `kind`. `FRAUD_UNAUTHORIZED` e compra nao reconhecida. `COMMERCIAL` nao e fraude. Nao ha modelo de escore neste projeto.
7. A regra fica no codigo. O arquivo `prompts/status_reply.txt` e so referencia.

## Quick-tools

Reaproveitadas do PRJ-001:

| ID | Uso neste projeto |
| --- | --- |
| `PRJ-001-QT-001` | Adapter Go; contrato novo de contestacao |
| `PRJ-001-QT-002` | Mesmo desenho de RLS; o schema de cartao esta neste projeto |
| `PRJ-001-QT-003` | Retriever da politica de contestacao |
| `PRJ-001-QT-004` | Redacao de PII em log |
| `PRJ-001-QT-005` | Fronteira de PII reaproveitada |
| `PRJ-001-QT-006` | Mesmo formato de evals offline |
| `PRJ-001-QT-007` | Mesmo formato de UAT com sign-off |

Criadas:

| ID | Funcao |
| --- | --- |
| `PRJ-002-QT-001` | Simulador SOAP do legado |
| `PRJ-002-QT-002` | Gerador de massa sintetica |
| `PRJ-002-QT-003` | Kit de descoberta e Delta |
| `PRJ-002-QT-004` | Metricas, alertas, runbook |
| `PRJ-002-QT-005` | Configuracao por cliente |

## O que e real, simulado e nao feito

- Real neste repositorio: codigo, testes, evals offline, UAT simulado, postmortem de incidente injetado.
- Simulado: banco, legado SOAP, atendentes, clientes, sign-off.
- Nao feito: deploy, Postgres em execucao, Docker neste ambiente, LLM, Salesforce, abertura de contestacao, motor de fraude.

## Como rodar

```bash
python3 quick-tools/PRJ-002-QT-002-synthetic-dispute-data/generate.py \
  --out projects/PRJ-002-contestacao-cartao-lastmile/data --client banco-aurora

python3 -m pytest -q projects/PRJ-002-contestacao-cartao-lastmile/tests
python3 projects/PRJ-002-contestacao-cartao-lastmile/src/evals.py
python3 projects/PRJ-002-contestacao-cartao-lastmile/src/uat.py
```

Laboratorio com SOAP + adapter + API:

```bash
bash projects/PRJ-002-contestacao-cartao-lastmile/scripts/run_lab.sh banco-aurora
```

Segundo cliente, so mudando a configuracao:

```bash
bash projects/PRJ-002-contestacao-cartao-lastmile/scripts/run_lab.sh cooperativa-serra-azul
```

## Day 2, UAT e segundo cliente

- Runbook: [`docs/runbook.md`](docs/runbook.md)
- Postmortem: [`docs/postmortem.md`](docs/postmortem.md)
- Limitacoes: [`docs/limitations.md`](docs/limitations.md)
- Descoberta: [`discovery/`](discovery/)
- Hackathon: [`hackathon/`](hackathon/README.md)

## Resultados medidos

Os testes, evals e UAT deste diretorio sao a medicao. Os numeros publicados no relatorio de evals e no UAT vem de execucao offline, sem modelo.
