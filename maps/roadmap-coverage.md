# Cobertura do roadmap FDE

Lista dos 94 itens rastreaveis (topicos + subtopicos). `coberto` significa que o repositorio tem artefato e teste ou documento executavel. `parcial` significa recorte incompleto. `aberto` ainda nao foi trabalhado neste ciclo.

Atualizado com PRJ-001 a PRJ-021.

| # | Item | Status | Evidencia |
| --- | --- | --- | --- |
| 1 | Delta | coberto | PRJ-001, PRJ-002 `discovery/delta.md` |
| 2 | UAT | coberto | PRJ-001-QT-007, PRJ-002 `src/uat.py` |
| 3 | Last-Mile Integration | coberto | PRJ-001, PRJ-002 adapter + SQL + politica |
| 4 | Day 2 Operations | coberto | PRJ-002-QT-004, runbook, postmortem |
| 5 | Productized Consulting | coberto | catalogo, PRJ-002-QT-005, segundo cliente |
| 6 | Embedded Engineering | coberto | PRJ-004 `docs/embedded-journal.md` |
| 7 | Introduction | coberto | PRJ-002 `docs/fde-role.md` |
| 8 | From X to FDE | coberto | PRJ-002 `docs/fde-role.md` |
| 9 | Roles & Responsibilities | coberto | auditoria, evals e deploy local no kind; nao e producao do cliente |
| 10 | FDE Tiers | coberto | PRJ-009 `tiers.md` |
| 11 | Learn a Language | coberto | Python, Go, Rust, C++ no hackathon |
| 12 | Python | coberto | quick-tools e orquestrador |
| 13 | JavaScript / TypeScript | coberto | PRJ-011 idempotencia em TypeScript compilado |
| 14 | Java / Scala | coberto | PRJ-010 consumidor Java; Scala nao usado |
| 15 | Go | coberto | PRJ-001-QT-001 |
| 16 | Rust | coberto | PRJ-001-QT-004 |
| 17 | C++ | coberto | PRJ-002 `hackathon/height_checker.cpp` |
| 18 | DSA & System Design | coberto | Height Checker + desenho last-mile |
| 19 | Git & GitHub | coberto | historico do repositorio |
| 20 | Linux Skills | coberto | PRJ-007 `scripts/diagnose.sh` |
| 21 | Frontend Skills | coberto | painel HTML/CSS/JS do PRJ-007 |
| 22 | CSS | coberto | `PRJ-007-QT-004-agent-dashboard/styles.css` |
| 23 | HTML | coberto | `PRJ-007-QT-004-agent-dashboard/index.html` |
| 24 | JavaScript | coberto | `app.js` e BFF Node |
| 25 | React | coberto | PRJ-011 render com react-dom/server; browser nao aberto |
| 26 | Backend Skills | coberto | PRJ-004 FastAPI em camadas |
| 27 | SQL | coberto | RLS, schema, `hackathon/sql_dates.sql` |
| 28 | Node.js | coberto | BFF `bff.js` do painel |
| 29 | PostgreSQL | coberto | PRJ-004 Postgres local com `CREATE POLICY` |
| 30 | NoSQL DBs | coberto | PRJ-005 armazenamento local de casos com esquema flexivel |
| 31 | APIs Design | coberto | OpenAPI do FastAPI e contrato Salesforce |
| 32 | GraphQL | coberto | PRJ-010 schema Strawberry com filtro de papel |
| 33 | Data Engineering Skills | coberto | PRJ-006 ingestao, harmonizacao e perfil |
| 34 | Data Modeling | coberto | perfil unificado e visao do agente |
| 35 | Data Pipelines | coberto | PRJ-005 log de eventos, consumidor idempotente e DLQ |
| 36 | Data Warehouses | coberto | DuckDB local no PRJ-006; Snowflake nao usado |
| 37 | Spark | coberto | PRJ-010 PySpark local |
| 38 | Airflow | coberto | PRJ-010 DAG importavel; scheduler web nao subiu |
| 39 | AI Engineering Skills | coberto | chamada a modelo local em PRJ-012; checkpoint aleatorio |
| 40 | LLM Fundamentals | coberto | contagem de tokens e geracao local; saida sem qualidade de atendimento |
| 41 | Prompt Engineering | coberto | PRJ-003-QT-004 e prompts do PRJ-002 |
| 42 | Context Engineering | coberto | visao do agente montada a partir do perfil unificado |
| 43 | RAGs | coberto | PRJ-001-QT-003 reusado na politica |
| 44 | Vector DBs | coberto | PRJ-010 indice local com cosseno e filtro de papel |
| 45 | Choosing Model Providers | coberto | comparacao fake vs modelo local; Bedrock nao chamado |
| 46 | Prompt Management | coberto | PRJ-003-QT-004 |
| 47 | AI Agents | coberto | PRJ-003 |
| 48 | Agent Architectures | coberto | subagents + passos deterministicos |
| 49 | Tools & Functions | coberto | FastMCP tools |
| 50 | Memory & State | coberto | sessao com identidade e historico |
| 51 | MCP | coberto | PRJ-003-QT-001 |
| 52 | Multi-Agents | coberto | PRJ-009 A2A local entre atendimento e cobranca |
| 53 | AI-Assisted Coding Tools | coberto | OpenCode respondeu a um pedido; outras CLIs sem sessao |
| 54 | Claude Code | parcial | CLI 2.1.358 instalada; sem login |
| 55 | Codex | parcial | CLI 0.180.0 instalada; sem sessao autenticada |
| 56 | Gemini | parcial | CLI 0.74.1 instalada; sem chave |
| 57 | Grok Build | coberto | este ciclo editou o repositorio e rodou testes nesta sessao |
| 58 | OpenClaw | coberto | turno local com Ollama e Qwen 0.5B; a resposta nao repetiu so `ok` |
| 59 | OpenCode | coberto | `opencode run` respondeu `ok` com modelo gratuito |
| 60 | Integration Engineering | coberto | SOAP, SQL, documentos |
| 61 | Working with Legacy Systems | coberto | simulador SOAP + adapter |
| 62 | Cloud Platforms | coberto | LocalStack, fake GCS e Azurite; nao sao contas reais |
| 63 | AWS | coberto | LocalStack: bucket, objeto e fila SQS |
| 64 | GCP | coberto | fake-gcs-server: bucket `fde-lab` |
| 65 | Azure | coberto | Azurite: container e blob `hello.txt` |
| 66 | Terraform | coberto | apply local em PRJ-012; nuvens nao aplicadas |
| 67 | Containers | coberto | imagem PRJ-010 construida e executada |
| 68 | Docker | coberto | `docker build` e `docker run` do laboratorio |
| 69 | Kubernetes | coberto | kind local; Deployment attend-runtime Ready |
| 70 | DevOps Skills | coberto | CI executa os testes de PRJ-001 a PRJ-009 |
| 71 | Observability | coberto | PRJ-002-QT-004 |
| 72 | Building Eval Pipelines | coberto | PRJ-001-QT-006, PRJ-002 evals |
| 73 | Debugging Agent Logic | coberto | PRJ-010 replay de trace |
| 74 | Inference Optimization | coberto | PRJ-010 cache de resposta |
| 75 | Security | coberto | sharing, RLS, PII e injection |
| 76 | DevSecOps | coberto | varredura de segredo no CI do PRJ-008 |
| 77 | API Security | coberto | JWT, 401/404 e chave de idempotencia |
| 78 | Authentication | coberto | JWT HS256 e verificacao de cliente |
| 79 | AI Governance | coberto | aprovacao humana, trilha e gate de expansao do PRJ-007 |
| 80 | Data Privacy & Compliance | coberto | redacao em log; RLS de acesso |
| 81 | MLOps | coberto | regressao de eval, modo sombra e gate de expansao |
| 82 | Discovery & Scoping | coberto | PRJ-002 `discovery/` |
| 83 | Requirements Gathering | coberto | `discovery/requirements.md` |
| 84 | Scoping & Sequencing | coberto | manifesto e recorte do P1 |
| 85 | Scope, Speed, Quality | coberto | `docs/scope-tradeoffs.md` |
| 86 | Business Acumen | coberto | PRJ-010 baseline com premissa declarada |
| 87 | Enterprise Workflow | coberto | papeis, carteiras e alcada de sharing no PRJ-004 |
| 88 | ROI & AI Impact | coberto | PRJ-007 `docs/roi.md` com premissas |
| 89 | Stakeholder Management | coberto | roleplay do VP |
| 90 | Product Feedback Loop | coberto | PRJ-007 `docs/feedback.md` |
| 91 | Time-to-Value | coberto | primeira consulta no laboratorio |
| 92 | Communication | coberto | PRJ-009 `docs/communication.md` |
| 93 | Technical Writing | coberto | READMEs, runbook, postmortem |
| 94 | Executive Reporting | coberto | `executive-report.md` |

## Contagem

- Cobertos: 91
- Parciais: 3
- Abertos: 0
- Total: 94

Itens `parcial` nao entram na conta de cobertura completa. A sequencia P1-P8 do plano esta no repositorio como PRJ-002 a PRJ-009. Itens abertos ou parciais pedem execucao real (cluster, Spark, Airflow, modelo, org Salesforce) ou ferramenta ainda nao usada.

## Nivel 2

Checks novos, fora da conta dos 94. `coberto` aqui significa que o laboratorio executou o check.

| # | Item | Status | Evidencia |
| --- | --- | --- | --- |
| L2-01 | Desenho A/B sintetico | coberto | PRJ-038 gera 800 usuarios com semente 7 |
| L2-02 | CUPED | coberto | variancia caiu de 143.064 para 71.562 |
| L2-03 | Analise bayesiana | coberto | NumPyro: P(lift>0)=1.0, IC 90% 3.331 a 5.345 |
| L2-04 | Relatorio de decisao | coberto | PRJ-038 `docs/decision.md`, decisao seguir |
| L2-05 | Conector legado no caso integrado | coberto | PRJ-039 consulta o simulador SOAP |
| L2-06 | Streaming no caso integrado | coberto | PRJ-039 grava o evento pelo pipeline do PRJ-017 |
| L2-07 | Tool calling MCP | coberto | tool FastMCP `lookup_case` |
| L2-08 | Evals do caso integrado | coberto | dois casos, status esperado |
| L2-09 | Deploy local em kind | coberto | deployment `prj039-case` Ready; resposta `prj-039` |
| L2-10 | OpenTelemetry | coberto | spans `legacy.soap` e `case.lookup` em memoria |
| L2-11 | Fila isolada por tenant | coberto | PRJ-040 aceita o mesmo id em tenants diferentes e recusa a duplicata no mesmo tenant |
| L2-12 | Gate de evals antes do deploy | coberto | PRJ-041 bloqueia o deploy quando um eval falha |
| L2-13 | Supervisor A2A com subagentes | coberto | PRJ-042 roteia status e cobranca |
| L2-14 | Human-in-the-loop | coberto | cobranca so executa depois da aprovacao |
| L2-15 | Evals de trajetoria | coberto | tres trajetorias esperadas passaram |
| L2-16 | RAG hibrido | coberto | BM25 e vetor bag-of-words com rerank |
| L2-17 | Groundedness e FastMCP | coberto | tool `search_policy` devolve trecho coberto pelas fontes |
| L2-18 | Go com RLS e SSE | coberto | `banco-lab` recebeu so `DSP-B1` no evento SSE |
| L2-19 | React TS | coberto | o componente renderizou o caso do tenant |
| L2-20 | Helm, kind e Terraform local | coberto | release `prj044` deployed; Terraform gravou `applied.txt` |
| L2-21 | T-Learner de uplift | coberto | uplift medio 0.213 em 600 linhas sinteticas |
| L2-22 | Calibracao | coberto | tabela previsto versus observado no grupo de controle |
| L2-23 | Monitoramento de drift | coberto | shift 0.024 sem alerta; shift 0.805 com alerta |
| L2-24 | Embeddings neurais locais | coberto | MiniLM no RAG; Recall@1 1.0, igual ao bag-of-words neste conjunto |
| L2-25 | Consumidores .NET e Java | coberto | os dois aceitaram `c1` e `c2` no topico `dispute-contract` |
| L2-26 | Teste de contrato Kafka | coberto | mensagem sem `event_id` ignorada; id repetido entra uma vez |
| L2-27 | Serverless no LocalStack | coberto | Terraform criou Lambda, SQS, DLQ e DynamoDB |
| L2-28 | Idempotencia e DLQ | coberto | segunda chave repetiu; pedido sem chave foi para a DLQ |
| L2-29 | API Gateway local | coberto | POST /events devolveu 200 |
| L2-30 | Redator de cartao em Rust | coberto | teste unitario e 20 mil linhas redigidas |
| L2-31 | Benchmark do redator | coberto | Rust 3.787 ms; Python 20.702 ms nesta maquina |
| L2-32 | dbt com DuckDB | coberto | seed, staging e mart rodaram; Snowflake nao foi usado |
| L2-33 | Testes de dados dbt | coberto | 6 testes passaram depois do status aceito |
| L2-34 | Redator Rust por HTTP | coberto | POST /redact devolveu `[cartao] pedido 42` |
| L2-35 | Status aceitos no dbt | coberto | `aberta` e `em_analise` passaram no teste accepted_values |
| L2-36 | Contrato sem amount | coberto | `c3` sem amount ficou de fora nos dois consumidores |
| L2-37 | Totais do mart dbt | coberto | aberta 2 casos e 25; em_analise 1 caso e 20 |
| L2-38 | Evento redigido no Kafka | coberto | `dispute-redacted` voltou com `[cartao]` e sem os digitos |
| L2-39 | .NET e Java leem o evento redigido | coberto | os dois imprimiram a confirmacao sem os digitos do cartao |
| L2-40 | Caso redigido na Lambda | coberto | a chave nova ficou no DynamoDB do LocalStack |
| L2-41 | Nota redigida no DynamoDB | coberto | o item gravado trouxe `[cartao]` e nao trouxe `4111` |
| L2-42 | Notas redigidas no dbt | coberto | o export local carregou no DuckDB e os 3 testes passaram |
| L2-43 | dbt rejeita digitos de cartao | coberto | o teste `no_card_digits` passou nas notas exportadas |
| L2-44 | Whisper medium local | coberto | tres frases sinteticas transcritas com faster-whisper medium |
| L2-45 | Eval de WER | coberto | WER medio tiny 0.950; medium 0.233 nesta execucao |
| L2-46 | Next.js com Keycloak local | coberto | token de `banco` devolveu so `DSP-B1`; sem token a API respondeu 401 |
| L2-47 | Backtest TimeSeriesSplit | coberto | MAE medio 1.066 em 4 folds |
| L2-48 | Intervalos P50 e P90 | coberto | ultimo ponto P50 46.753 e P90 48.433; cobertura P90 0.765 |
| L2-49 | Indice da trilha de estudo | coberto | `maps/README.md` ordena a revisao do nivel 1 ao 2 |
