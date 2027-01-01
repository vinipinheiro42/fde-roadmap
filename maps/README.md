# Trilha de estudo

Os PRs deste repositorio estao empilhados. Cada um parte do anterior. A revisao sugerida segue o numero do PR, do menor para o maior. Nao ha merge automatico.

Os 94 checks do roadmap estao em [`roadmap-coverage.md`](roadmap-coverage.md). O nivel 1 fecha em 91 cobertos e 3 parciais: Claude Code, Codex e Gemini dependem de conta e ficaram sem login. O nivel 2 comeca em L2-01.

Labs locais usados no lugar de servicos pagos: LocalStack, Redpanda, DuckDB, Keycloak, kind e faster-whisper. Os READMEs dizem o que foi executado e o que ficou simulado.

## Nivel 1

Comece pelo caso de contestacao e siga ate o portal, os labs locais e os aprofundamentos.

| Ordem | PR | Tema |
| --- | --- | --- |
| 1 | #1 | Contestacao de cartao |
| 2 | #2 | Agente de atendimento |
| 3 | #4 a #9 | CRM, fraude, perfil, LLMOps, multi-tenant e capstone |
| 4 | #10 a #13 | Spark, portal poliglota, kind e portal N1 |
| 5 | #14 a #21 | Labs locais, voz, conectores, streaming, edge, plataforma, Vue/Angular e OpenClaw |
| 6 | #22 a #29 | Aprofundamentos, gateway, serverless, SQS, DynamoDB e intencao poliglota |
| 7 | #30 a #37 | Voz ponta a ponta, contratos, isolamento, filtros e localhost |

O PR #3 nao aparece na lista aberta.

## Nivel 2

Depois do #37, a trilha passa a integrar pecas.

| Ordem | PR | Tema |
| --- | --- | --- |
| 1 | #38 | Experimento A/B com CUPED e NumPyro |
| 2 | #39 | Caso FDE com legado, streaming, MCP, evals e kind |
| 3 | #40 a #42 | Multi-tenant, gate de evals e supervisor A2A |
| 4 | #43 e #46 | RAG hibrido e embeddings MiniLM |
| 5 | #44 | Go, RLS, React, Helm e Terraform |
| 6 | #45 | T-Learner, calibracao e drift |
| 7 | #47 e #53 | Kafka em .NET e Java, com contrato |
| 8 | #48 | Serverless no LocalStack |
| 9 | #49 e #51 | Redator Rust e HTTP local |
| 10 | #50, #52 e #54 | dbt com DuckDB |
| 11 | #55 a #60 | Evento redigido, consumidores, Lambda e dbt |
| 12 | #61 | Whisper medium e WER |
| 13 | #62 | Next.js com Keycloak e o servico Go |
| 14 | #63 | Serie temporal com backtest e P50/P90 |

## Como revisar

1. Abra o PR na ordem da tabela.
2. Leia o README do projeto e o check correspondente em `roadmap-coverage.md`.
3. Confira se o CI do PR esta verde.
4. Trate numero de laboratorio como resultado daquela execucao, nao como metrica de producao.
