# Cobertura do roadmap FDE

Lista dos 94 itens rastreaveis (topicos + subtopicos). `coberto` significa que o repositorio tem artefato e teste ou documento executavel. `parcial` significa recorte incompleto. `aberto` ainda nao foi trabalhado neste ciclo.

Atualizado com PRJ-001 a PRJ-009.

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
| 9 | Roles & Responsibilities | parcial | auditoria e evals feitas; deploy de nuvem nao |
| 10 | FDE Tiers | coberto | PRJ-009 `tiers.md` |
| 11 | Learn a Language | coberto | Python, Go, Rust, C++ no hackathon |
| 12 | Python | coberto | quick-tools e orquestrador |
| 13 | JavaScript / TypeScript | aberto | P6/P8 |
| 14 | Java / Scala | aberto | P4 opcional |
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
| 25 | React | aberto | P6/P8 |
| 26 | Backend Skills | coberto | PRJ-004 FastAPI em camadas |
| 27 | SQL | coberto | RLS, schema, `hackathon/sql_dates.sql` |
| 28 | Node.js | coberto | BFF `bff.js` do painel |
| 29 | PostgreSQL | coberto | PRJ-004 Postgres local com `CREATE POLICY` |
| 30 | NoSQL DBs | coberto | PRJ-005 armazenamento local de casos com esquema flexivel |
| 31 | APIs Design | coberto | OpenAPI do FastAPI e contrato Salesforce |
| 32 | GraphQL | parcial | seletor de campos no PRJ-006; sem servidor GraphQL |
| 33 | Data Engineering Skills | coberto | PRJ-006 ingestao, harmonizacao e perfil |
| 34 | Data Modeling | coberto | perfil unificado e visao do agente |
| 35 | Data Pipelines | coberto | PRJ-005 log de eventos, consumidor idempotente e DLQ |
| 36 | Data Warehouses | coberto | DuckDB local no PRJ-006; Snowflake nao usado |
| 37 | Spark | aberto | P5 |
| 38 | Airflow | parcial | orquestrador local em sequencia; Airflow nao instalado |
| 39 | AI Engineering Skills | parcial | retriever e orquestrador; sem LLM |
| 40 | LLM Fundamentals | parcial | provedor falso; sem modelo real |
| 41 | Prompt Engineering | coberto | PRJ-003-QT-004 e prompts do PRJ-002 |
| 42 | Context Engineering | coberto | visao do agente montada a partir do perfil unificado |
| 43 | RAGs | coberto | PRJ-001-QT-003 reusado na politica |
| 44 | Vector DBs | aberto | P5 |
| 45 | Choosing Model Providers | parcial | adaptador fake/Bedrock; Bedrock nao chamado |
| 46 | Prompt Management | coberto | PRJ-003-QT-004 |
| 47 | AI Agents | coberto | PRJ-003 |
| 48 | Agent Architectures | coberto | subagents + passos deterministicos |
| 49 | Tools & Functions | coberto | FastMCP tools |
| 50 | Memory & State | coberto | sessao com identidade e historico |
| 51 | MCP | coberto | PRJ-003-QT-001 |
| 52 | Multi-Agents | coberto | PRJ-009 A2A local entre atendimento e cobranca |
| 53 | AI-Assisted Coding Tools | aberto | nao documentado como entrega |
| 54 | Claude Code | aberto | |
| 55 | Codex | aberto | |
| 56 | Gemini | aberto | |
| 57 | Grok Build | aberto | |
| 58 | OpenClaw | aberto | |
| 59 | OpenCode | aberto | |
| 60 | Integration Engineering | coberto | SOAP, SQL, documentos |
| 61 | Working with Legacy Systems | coberto | simulador SOAP + adapter |
| 62 | Cloud Platforms | parcial | receitas PRJ-001 nao aplicadas |
| 63 | AWS | parcial | receita Terraform nao aplicada |
| 64 | GCP | parcial | receita Terraform nao aplicada |
| 65 | Azure | parcial | receita Terraform nao aplicada |
| 66 | Terraform | parcial | arquivos em `providers/`; sem apply |
| 67 | Containers | parcial | Dockerfile e Compose escritos; Docker nao executado aqui |
| 68 | Docker | parcial | idem |
| 69 | Kubernetes | parcial | chart Helm com probes; cluster nao executado |
| 70 | DevOps Skills | coberto | CI executa os testes de PRJ-001 a PRJ-009 |
| 71 | Observability | coberto | PRJ-002-QT-004 |
| 72 | Building Eval Pipelines | coberto | PRJ-001-QT-006, PRJ-002 evals |
| 73 | Debugging Agent Logic | parcial | trace por turno; sem replay |
| 74 | Inference Optimization | aberto | P6/P7 |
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
| 86 | Business Acumen | parcial | baseline de atendimento declarado como premissa |
| 87 | Enterprise Workflow | coberto | papeis, carteiras e alcada de sharing no PRJ-004 |
| 88 | ROI & AI Impact | coberto | PRJ-007 `docs/roi.md` com premissas |
| 89 | Stakeholder Management | coberto | roleplay do VP |
| 90 | Product Feedback Loop | coberto | PRJ-007 `docs/feedback.md` |
| 91 | Time-to-Value | coberto | primeira consulta no laboratorio |
| 92 | Communication | coberto | PRJ-009 `docs/communication.md` |
| 93 | Technical Writing | coberto | READMEs, runbook, postmortem |
| 94 | Executive Reporting | coberto | `executive-report.md` |

## Contagem

- Cobertos: 65
- Parciais: 16
- Abertos: 13
- Total: 94

Itens `parcial` nao entram na conta de cobertura completa. A sequencia P1-P8 do plano esta no repositorio como PRJ-002 a PRJ-009. Itens abertos ou parciais pedem execucao real (cluster, Spark, Airflow, modelo, org Salesforce) ou ferramenta ainda nao usada.
