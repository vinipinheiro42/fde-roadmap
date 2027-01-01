# Cobertura do roadmap FDE

Lista dos 94 itens rastreaveis (topicos + subtopicos). `coberto` significa que o repositorio tem artefato e teste ou documento executavel. `parcial` significa recorte incompleto. `aberto` ainda nao foi trabalhado neste ciclo.

Atualizado com PRJ-001 e PRJ-002.

| # | Item | Status | Evidencia |
| --- | --- | --- | --- |
| 1 | Delta | coberto | PRJ-001, PRJ-002 `discovery/delta.md` |
| 2 | UAT | coberto | PRJ-001-QT-007, PRJ-002 `src/uat.py` |
| 3 | Last-Mile Integration | coberto | PRJ-001, PRJ-002 adapter + SQL + politica |
| 4 | Day 2 Operations | coberto | PRJ-002-QT-004, runbook, postmortem |
| 5 | Productized Consulting | coberto | catalogo, PRJ-002-QT-005, segundo cliente |
| 6 | Embedded Engineering | aberto | previsto no P3/P8 |
| 7 | Introduction | coberto | PRJ-002 `docs/fde-role.md` |
| 8 | From X to FDE | coberto | PRJ-002 `docs/fde-role.md` |
| 9 | Roles & Responsibilities | parcial | auditoria e evals feitas; deploy de nuvem nao |
| 10 | FDE Tiers | aberto | previsto no P8 |
| 11 | Learn a Language | coberto | Python, Go, Rust, C++ no hackathon |
| 12 | Python | coberto | quick-tools e orquestrador |
| 13 | JavaScript / TypeScript | aberto | P6/P8 |
| 14 | Java / Scala | aberto | P4 opcional |
| 15 | Go | coberto | PRJ-001-QT-001 |
| 16 | Rust | coberto | PRJ-001-QT-004 |
| 17 | C++ | coberto | PRJ-002 `hackathon/height_checker.cpp` |
| 18 | DSA & System Design | coberto | Height Checker + desenho last-mile |
| 19 | Git & GitHub | coberto | historico do repositorio |
| 20 | Linux Skills | parcial | scripts do laboratorio; sem diagnostico de host |
| 21 | Frontend Skills | aberto | P6/P8 |
| 22 | CSS | aberto | P6/P8 |
| 23 | HTML | aberto | P6/P8 |
| 24 | JavaScript | aberto | P6/P8 |
| 25 | React | aberto | P6/P8 |
| 26 | Backend Skills | parcial | API HTTP stdlib; sem FastAPI |
| 27 | SQL | coberto | RLS, schema, `hackathon/sql_dates.sql` |
| 28 | Node.js | aberto | P6 opcional |
| 29 | PostgreSQL | parcial | `schema/postgres.sql`; testes em SQLite |
| 30 | NoSQL DBs | aberto | P4/P7 |
| 31 | APIs Design | parcial | `/v1/disputes` e `/v1/attend`; sem OpenAPI novo |
| 32 | GraphQL | aberto | P5 |
| 33 | Data Engineering Skills | aberto | P5 |
| 34 | Data Modeling | parcial | tabelas de contestacao; sem modelo unificado |
| 35 | Data Pipelines | aberto | P4/P5 |
| 36 | Data Warehouses | aberto | P5 |
| 37 | Spark | aberto | P5 |
| 38 | Airflow | aberto | P5 |
| 39 | AI Engineering Skills | parcial | retriever e orquestrador; sem LLM |
| 40 | LLM Fundamentals | aberto | P2/P6 |
| 41 | Prompt Engineering | parcial | prompt versionado; codigo decide |
| 42 | Context Engineering | aberto | P2/P5 |
| 43 | RAGs | coberto | PRJ-001-QT-003 reusado na politica |
| 44 | Vector DBs | aberto | P5 |
| 45 | Choosing Model Providers | aberto | P2/P6 |
| 46 | Prompt Management | parcial | `prompts/status_reply.txt` |
| 47 | AI Agents | aberto | P2 |
| 48 | Agent Architectures | aberto | P2 |
| 49 | Tools & Functions | parcial | ferramentas deterministicas, sem agent loop |
| 50 | Memory & State | aberto | P2 |
| 51 | MCP | aberto | P2 |
| 52 | Multi-Agents | aberto | P8 |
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
| 69 | Kubernetes | aberto | P6/P7 |
| 70 | DevOps Skills | parcial | testes locais; CI adicionado neste ciclo |
| 71 | Observability | coberto | PRJ-002-QT-004 |
| 72 | Building Eval Pipelines | coberto | PRJ-001-QT-006, PRJ-002 evals |
| 73 | Debugging Agent Logic | aberto | P2 |
| 74 | Inference Optimization | aberto | P6/P7 |
| 75 | Security | parcial | RLS e PII; sem defesa de agente |
| 76 | DevSecOps | aberto | P4/P7 |
| 77 | API Security | parcial | validacao minima; sem auth de producao |
| 78 | Authentication | aberto | P3 |
| 79 | AI Governance | aberto | P3/P6 |
| 80 | Data Privacy & Compliance | coberto | redacao em log; RLS de acesso |
| 81 | MLOps | aberto | P4/P6 |
| 82 | Discovery & Scoping | coberto | PRJ-002 `discovery/` |
| 83 | Requirements Gathering | coberto | `discovery/requirements.md` |
| 84 | Scoping & Sequencing | coberto | manifesto e recorte do P1 |
| 85 | Scope, Speed, Quality | coberto | `docs/scope-tradeoffs.md` |
| 86 | Business Acumen | parcial | baseline de atendimento declarado como premissa |
| 87 | Enterprise Workflow | aberto | P3/P5 |
| 88 | ROI & AI Impact | aberto | P6/P8 |
| 89 | Stakeholder Management | parcial | areas do UAT; sem roleplay |
| 90 | Product Feedback Loop | aberto | P6 |
| 91 | Time-to-Value | coberto | primeira consulta no laboratorio |
| 92 | Communication | aberto | |
| 93 | Technical Writing | coberto | READMEs, runbook, postmortem |
| 94 | Executive Reporting | aberto | P6/P8 |

## Contagem

- Cobertos: 27
- Parciais: 22
- Abertos: 45
- Total: 94

Itens `parcial` nao entram na conta de cobertura completa. O ciclo seguinte deve fechar parciais e abrir os itens de agente (P2).
