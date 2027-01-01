# Catálogo — FDE Roadmap

Índice único de todos os itens do repositório. Para achar uma peça: pegue o ID no mapa ou no projeto e procure aqui.

| ID | Tipo | Nome | Linguagem/Stack | Tópico do Roadmap FDE | Projeto | Providers disponíveis |
| --- | --- | --- | --- | --- | --- | --- |
| `PRJ-001` | Projeto | [Seguradora — Last-Mile Integration](projects/PRJ-001-seguradora-lastmile/README.md) | Go + Python + Rust | FDE Glossary: Delta · Last-Mile Integration · UAT | PRJ-001 | AWS, GCP, Azure, Salesforce |
| `PRJ-001-QT-001` | Quick-tool | [Adapter Go REST→SOAP](quick-tools/PRJ-001-QT-001-go-soap-rest-adapter/README.md) | Go 1.23 (stdlib) | Last-Mile Integration | PRJ-001, PRJ-002 | [AWS](providers/aws/PRJ-001-QT-001-PRV-AWS/README.md), [GCP](providers/gcp/PRJ-001-QT-001-PRV-GCP/README.md), [Azure](providers/azure/PRJ-001-QT-001-PRV-AZR/README.md), [Salesforce](providers/salesforce/PRJ-001-QT-001-PRV-SF/README.md) |
| `PRJ-001-QT-002` | Quick-tool | [Conector Python SQL + RLS](quick-tools/PRJ-001-QT-002-py-sql-rls-connector/README.md) | Python 3 (sqlite3, pytest) | Last-Mile Integration | PRJ-001 | — |
| `PRJ-001-QT-003` | Quick-tool | [Retriever Python RAG de PDFs](quick-tools/PRJ-001-QT-003-py-pdf-rag-retriever/README.md) | Python 3 (stdlib, pytest) | Last-Mile Integration | PRJ-001, PRJ-002 | — |
| `PRJ-001-QT-004` | Quick-tool | [Gateway Rust de redação de PII](quick-tools/PRJ-001-QT-004-rust-pii-gateway/README.md) | Rust (somente std) | Last-Mile Integration · Segurança/PII | PRJ-001, PRJ-002 | — |
| `PRJ-001-QT-005` | Quick-tool | [Orquestrador & Tool Router Python + Rust PII](quick-tools/PRJ-001-QT-005-py-orchestrator-router/README.md) | Python 3 + Rust CLI (pytest) | Last-Mile Integration · Orquestração | PRJ-001, PRJ-002 | — |
| `PRJ-001-QT-006` | Quick-tool | [Harness Automatizado de Evals + Golden Dataset](quick-tools/PRJ-001-QT-006-py-evals-harness/README.md) | Python 3 (stdlib, pytest) | Evals · Go/No-Go Gates | PRJ-001 | — |
| `PRJ-001-QT-007` | Quick-tool | [Runner Formal de UAT & Sign-off Report](quick-tools/PRJ-001-QT-007-py-uat-runner/README.md) | Python 3 (stdlib, pytest) | UAT · Sign-off | PRJ-001 | — |
| `PRJ-001-QT-001-PRV-AWS` | Provider | [ECS Fargate privado + PrivateLink + KMS](providers/aws/PRJ-001-QT-001-PRV-AWS/README.md) | Terraform (AWS) | Deploy / VPC do cliente | PRJ-001 | AWS |
| `PRJ-001-QT-001-PRV-GCP` | Provider | [Cloud Run privado + VPC Connector + Secret Manager](providers/gcp/PRJ-001-QT-001-PRV-GCP/README.md) | Terraform (Google) | Deploy / VPC do cliente | PRJ-001 | GCP |
| `PRJ-001-QT-001-PRV-AZR` | Provider | [Container Apps + Private Endpoint + Key Vault](providers/azure/PRJ-001-QT-001-PRV-AZR/README.md) | Terraform (AzureRM) | Deploy / VPC do cliente | PRJ-001 | Azure |
| `PRJ-001-QT-001-PRV-SF` | Provider | [Named Credential + External Service + Agentforce Action + Data 360](providers/salesforce/PRJ-001-QT-001-PRV-SF/README.md) | OpenAPI 3.0 + YAML | Enterprise Software FDE | PRJ-001 | Salesforce |
| `PRJ-002` | Projeto | [Contestacao de cartao — Last-Mile](projects/PRJ-002-contestacao-cartao-lastmile/README.md) | Go + Python + Rust | Delta · Last-Mile · UAT · Day 2 · Productized Consulting | PRJ-002 | — |
| `PRJ-002-QT-001` | Quick-tool | [Simulador SOAP de contestacoes](quick-tools/PRJ-002-QT-001-soap-legacy-simulator/README.md) | Python 3 (stdlib) | Working with Legacy Systems | PRJ-002 | — |
| `PRJ-002-QT-002` | Quick-tool | [Gerador de massa sintetica de contestacao](quick-tools/PRJ-002-QT-002-synthetic-dispute-data/README.md) | Python 3 (stdlib) | SQL · dados sinteticos | PRJ-002 | — |
| `PRJ-002-QT-003` | Quick-tool | [Kit de descoberta e Delta](quick-tools/PRJ-002-QT-003-discovery-delta-kit/README.md) | Markdown + Python | Discovery & Scoping | PRJ-002 | — |
| `PRJ-002-QT-004` | Quick-tool | [Observabilidade e runbook de Day 2](quick-tools/PRJ-002-QT-004-day2-observability/README.md) | Python 3 (stdlib) | Day 2 Operations · Observability | PRJ-002 | — |
| `PRJ-002-QT-005` | Quick-tool | [Empacotamento por cliente](quick-tools/PRJ-002-QT-005-client-packaging/README.md) | YAML + Python | Productized Consulting | PRJ-002 | — |
| `PRJ-003` | Projeto | [Agente de atendimento com subagents](projects/PRJ-003-agente-atendimento-subagents/README.md) | Python + FastMCP | Agent Architectures · MCP · Tools | PRJ-003 | — |
| `PRJ-003-QT-001` | Quick-tool | [Servidor FastMCP de atendimento](quick-tools/PRJ-003-QT-001-fastmcp-attend-server/README.md) | Python + FastMCP | MCP · Tools & Functions | PRJ-003 | — |
| `PRJ-003-QT-002` | Quick-tool | [Roteador de subagents](quick-tools/PRJ-003-QT-002-subagent-router/README.md) | Python 3 | Agent Architectures | PRJ-003 | — |
| `PRJ-003-QT-003` | Quick-tool | [Adaptador de provedores de modelo](quick-tools/PRJ-003-QT-003-model-provider-adapter/README.md) | Python 3 | Choosing Model Providers | PRJ-003 | — |
| `PRJ-003-QT-004` | Quick-tool | [Registro de prompts](quick-tools/PRJ-003-QT-004-prompt-registry/README.md) | Arquivos + Python | Prompt Management | PRJ-003 | — |
| `PRJ-003-QT-005` | Quick-tool | [Casos no formato Testing Center](quick-tools/PRJ-003-QT-005-testing-center-cases/README.md) | YAML + Python | Building Eval Pipelines | PRJ-003 | — |
| `PRJ-003-QT-006` | Quick-tool | [Defesa contra prompt injection](quick-tools/PRJ-003-QT-006-prompt-injection-guard/README.md) | Python 3 | Security | PRJ-003 | — |
| `PRJ-003-QT-007` | Quick-tool | [Aprovacao humana e auditoria](quick-tools/PRJ-003-QT-007-human-approval-audit/README.md) | Python 3 | AI Governance | PRJ-003 | — |
| `PRJ-004` | Projeto | [Sharing e visibilidade no CRM](projects/PRJ-004-sharing-visibility-crm/README.md) | Python + Postgres + FastAPI | Sharing · Authentication · APIs | PRJ-004 | Salesforce (spec) |
| `PRJ-004-QT-001` | Quick-tool | [Modelo de sharing e visibilidade](quick-tools/PRJ-004-QT-001-sharing-visibility/README.md) | Python + Postgres | Security · Data Privacy | PRJ-004 | — |
| `PRJ-004-QT-002` | Quick-tool | [Matriz de testes de acesso](quick-tools/PRJ-004-QT-002-access-test-matrix/README.md) | Python 3 | Security | PRJ-004 | — |
| `PRJ-004-QT-003` | Quick-tool | [Verificacao de identidade](quick-tools/PRJ-004-QT-003-customer-identity/README.md) | Python + JWT | Authentication | PRJ-004 | — |
| `PRJ-004-QT-004` | Quick-tool | [Chave de idempotencia](quick-tools/PRJ-004-QT-004-idempotency-key/README.md) | Python + Postgres | API Security | PRJ-004 | — |
| `PRJ-004-QT-005` | Quick-tool | [Integracao em camadas](quick-tools/PRJ-004-QT-005-layered-integration/README.md) | FastAPI | APIs Design · Integration | PRJ-004 | [Salesforce](providers/salesforce/PRJ-004-QT-005-PRV-SF/README.md) |
| `PRJ-004-QT-005-PRV-SF` | Provider | [Named Credential + External Service + Action](providers/salesforce/PRJ-004-QT-005-PRV-SF/README.md) | OpenAPI + YAML | Enterprise Software FDE | PRJ-004 | Salesforce |
| `PRJ-005` | Projeto | [Fraude e eventos assincronos](projects/PRJ-005-fraude-eventos-assincronos/README.md) | Python | NoSQL · Pipelines · Day 2 | PRJ-005 | AWS (spec) |
| `PRJ-005-QT-001` | Quick-tool | [Log de eventos idempotente](quick-tools/PRJ-005-QT-001-idempotent-event-log/README.md) | Python 3 | Data Pipelines | PRJ-005 | — |
| `PRJ-005-QT-002` | Quick-tool | [Worker assincrono](quick-tools/PRJ-005-QT-002-async-worker/README.md) | Python 3 | APIs · retry · DLQ | PRJ-005 | — |
| `PRJ-005-QT-003` | Quick-tool | [Escore bayesiano](quick-tools/PRJ-005-QT-003-bayes-priority/README.md) | Python 3 | MLOps parcial | PRJ-005 | — |
| `PRJ-005-QT-004` | Quick-tool | [Armazenamento local de casos](quick-tools/PRJ-005-QT-004-local-case-store/README.md) | Python 3 | NoSQL | PRJ-005 | — |
| `PRJ-005-QT-005-PRV-AWS` | Provider | [SQS, DLQ e DynamoDB](providers/aws/PRJ-005-QT-005-PRV-AWS/README.md) | Terraform | AWS | PRJ-005 | AWS |
| `PRJ-006` | Projeto | [Perfil unificado](projects/PRJ-006-perfil-unificado/README.md) | Python + DuckDB | Data Modeling · Pipelines | PRJ-006 | — |
| `PRJ-006-QT-001` | Quick-tool | [Ingestao e harmonizacao](quick-tools/PRJ-006-QT-001-ingest-harmonize/README.md) | Python 3 | Data Pipelines | PRJ-006 | — |
| `PRJ-006-QT-002` | Quick-tool | [Resolucao de identidade](quick-tools/PRJ-006-QT-002-identity-resolution/README.md) | Python 3 | Data Modeling | PRJ-006 | — |
| `PRJ-006-QT-003` | Quick-tool | [Perfil unificado](quick-tools/PRJ-006-QT-003-unified-profile/README.md) | Python 3 | Context Engineering | PRJ-006 | — |
| `PRJ-006-QT-004` | Quick-tool | [Retriever com filtro de acesso](quick-tools/PRJ-006-QT-004-access-filtered-retriever/README.md) | Python 3 | RAGs | PRJ-006 | — |
| `PRJ-006-QT-005` | Quick-tool | [Orquestracao local](quick-tools/PRJ-006-QT-005-pipeline-orchestrator/README.md) | Python 3 | Data Pipelines | PRJ-006 | — |
| `PRJ-006-QT-006` | Quick-tool | [Adaptador DuckDB](quick-tools/PRJ-006-QT-006-warehouse-adapter/README.md) | DuckDB | Data Warehouses | PRJ-006 | — |
| `PRJ-006-QT-007` | Quick-tool | [Consulta de campos](quick-tools/PRJ-006-QT-007-graphql-profile/README.md) | Python 3 | GraphQL parcial | PRJ-006 | — |
| `PRJ-007` | Projeto | [Rollout LLMOps de suporte](projects/PRJ-007-llmops-rollout/README.md) | Python + HTML + Node | LLMOps · frontend · stakeholder | PRJ-007 | — |
| `PRJ-007-QT-001` | Quick-tool | [Evals com regressao](quick-tools/PRJ-007-QT-001-eval-regression/README.md) | Python 3 | Building Eval Pipelines | PRJ-007 | — |
| `PRJ-007-QT-002` | Quick-tool | [Avaliador multi-turno](quick-tools/PRJ-007-QT-002-multiturn-eval/README.md) | Python 3 | Evals | PRJ-007 | — |
| `PRJ-007-QT-003` | Quick-tool | [Modo sombra](quick-tools/PRJ-007-QT-003-shadow-mode/README.md) | Python 3 | LLMOps | PRJ-007 | — |
| `PRJ-007-QT-004` | Quick-tool | [Painel do agente](quick-tools/PRJ-007-QT-004-agent-dashboard/README.md) | HTML/CSS/JS + Node | Frontend | PRJ-007 | — |
| `PRJ-007-QT-005` | Quick-tool | [Chart Helm](quick-tools/PRJ-007-QT-005-helm-chart/README.md) | Helm | Kubernetes parcial | PRJ-007 | — |
| `PRJ-007-QT-006` | Quick-tool | [Analise de experimento](quick-tools/PRJ-007-QT-006-experiment-analysis/README.md) | Python 3 | ROI | PRJ-007 | — |
| `PRJ-007-QT-007` | Quick-tool | [Roleplay e relatorio](quick-tools/PRJ-007-QT-007-roleplay-exec-kit/README.md) | Markdown | Executive Reporting | PRJ-007 | — |
| `PRJ-008` | Projeto | [Plataforma multi-tenant](projects/PRJ-008-plataforma-multitenant/README.md) | Python | Security · Day 2 | PRJ-008 | — |
| `PRJ-008-QT-001` | Quick-tool | [Contexto de tenant](quick-tools/PRJ-008-QT-001-tenant-context/README.md) | Python 3 | Security | PRJ-008 | — |
| `PRJ-008-QT-002` | Quick-tool | [Cota por tenant](quick-tools/PRJ-008-QT-002-tenant-quota/README.md) | Python 3 | Security | PRJ-008 | — |
| `PRJ-008-QT-003` | Quick-tool | [Testes de isolamento](quick-tools/PRJ-008-QT-003-isolation-tests/README.md) | Python 3 | Security | PRJ-008 | — |
| `PRJ-008-QT-004` | Quick-tool | [Failover e recuperacao](quick-tools/PRJ-008-QT-004-failover/README.md) | Python 3 | Day 2 | PRJ-008 | — |
| `PRJ-008-QT-005` | Quick-tool | [Varredura de segredo](quick-tools/PRJ-008-QT-005-ci-secret-scan/README.md) | Python 3 | DevSecOps | PRJ-008 | — |
| `PRJ-009` | Projeto | [Empresa agentica capstone](projects/PRJ-009-empresa-agentica/README.md) | Python | Multi-Agents · A2A | PRJ-009 | — |
| `PRJ-009-QT-001` | Quick-tool | [A2A local](quick-tools/PRJ-009-QT-001-a2a-local/README.md) | Python 3 | Multi-Agents | PRJ-009 | — |
| `PRJ-009-QT-002` | Quick-tool | [Registro de agentes](quick-tools/PRJ-009-QT-002-agent-registry/README.md) | Python 3 | MCP · A2A | PRJ-009 | — |
| `PRJ-009-QT-003` | Quick-tool | [Configuracao multi-cliente](quick-tools/PRJ-009-QT-003-multi-client-config/README.md) | YAML | Productized Consulting | PRJ-009 | — |
| `PRJ-009-QT-004` | Quick-tool | [Pacote de engajamento](quick-tools/PRJ-009-QT-004-engagement-pack/README.md) | Markdown | FDE Tiers · handoff | PRJ-009 | — |
| `PRJ-010` | Projeto | [Lacunas de runtime](projects/PRJ-010-runtime-gaps/README.md) | Python + Java + Docker | Spark · Airflow · GraphQL | PRJ-010 | — |
| `PRJ-010-QT-001` | Quick-tool | [PySpark local](quick-tools/PRJ-010-QT-001-spark-local/README.md) | PySpark | Spark | PRJ-010 | — |
| `PRJ-010-QT-002` | Quick-tool | [DAG Airflow](quick-tools/PRJ-010-QT-002-airflow-dag/README.md) | Airflow | Airflow | PRJ-010 | — |
| `PRJ-010-QT-003` | Quick-tool | [Servidor GraphQL](quick-tools/PRJ-010-QT-003-graphql-server/README.md) | Strawberry | GraphQL | PRJ-010 | — |
| `PRJ-010-QT-004` | Quick-tool | [Consumidor Java](quick-tools/PRJ-010-QT-004-java-consumer/README.md) | Java | Java | PRJ-010 | — |
| `PRJ-010-QT-005` | Quick-tool | [Indice vetorial local](quick-tools/PRJ-010-QT-005-local-vector-index/README.md) | Python 3 | Vector DBs | PRJ-010 | — |
| `PRJ-010-QT-006` | Quick-tool | [Replay de trace](quick-tools/PRJ-010-QT-006-trace-replay/README.md) | Python 3 | Debugging Agent Logic | PRJ-010 | — |
| `PRJ-010-QT-007` | Quick-tool | [Cache de inferencia](quick-tools/PRJ-010-QT-007-inference-cache/README.md) | Python 3 | Inference Optimization | PRJ-010 | — |
| `PRJ-010-QT-008` | Quick-tool | [Baseline de negocio](quick-tools/PRJ-010-QT-008-business-baseline/README.md) | Python 3 | Business Acumen | PRJ-010 | — |
| `PRJ-011` | Projeto | [Poliglota e portal React](projects/PRJ-011-polyglot-portal/README.md) | Python, TS, Go, Java, Rust, .NET, React | TypeScript · React | PRJ-011 | — |
| `PRJ-011-QT-001` | Quick-tool | [Idempotencia poliglota](quick-tools/PRJ-011-QT-001-polyglot-idempotency/README.md) | 7 linguagens | TypeScript | PRJ-011 | — |
| `PRJ-011-QT-002` | Quick-tool | [Portal React](quick-tools/PRJ-011-QT-002-react-portal/README.md) | React | React | PRJ-011 | — |
| `PRJ-012` | Projeto | [Runtime de laboratorio](projects/PRJ-012-lab-runtime/README.md) | kind + Terraform + transformers | Kubernetes · Terraform · LLM | PRJ-012 | — |
| `PRJ-012-QT-001` | Quick-tool | [Modelo local](quick-tools/PRJ-012-QT-001-local-model/README.md) | transformers | LLM Fundamentals | PRJ-012 | — |
| `PRJ-012-QT-002` | Quick-tool | [Comparacao de provedores](quick-tools/PRJ-012-QT-002-provider-compare/README.md) | Python 3 | Choosing Model Providers | PRJ-012 | — |
| `PRJ-013` | Projeto | [Portal full stack N1](projects/PRJ-013-portal-fullstack/README.md) | TypeScript + React + Vue + Node | Frontend | PRJ-013 | — |
| `PRJ-014` | Projeto | [Labs locais](projects/PRJ-014-local-labs/README.md) | OpenCode + emuladores | Cloud · coding tools | PRJ-014 | LocalStack, fake GCS, Azurite |
| `PRJ-015` | Projeto | [Agente de voz N2](projects/PRJ-015-agente-voz/README.md) | Python + espeak + Whisper tiny | Voz · atendimento | PRJ-015 | — |
| `PRJ-016` | Projeto | [Conectores N3](projects/PRJ-016-conectores/README.md) | Java 21 + .NET 8 + Postgres | Conectores · idempotencia | PRJ-016 | — |
| `PRJ-017` | Projeto | [Streaming N4](projects/PRJ-017-streaming/README.md) | Redpanda + DuckDB | Kafka · warehouse | PRJ-017 | — |
| `PRJ-018` | Projeto | [Edge offline N5](projects/PRJ-018-edge-offline/README.md) | Python | Edge · offline | PRJ-018 | — |
| `PRJ-019` | Projeto | [Plataforma empresarial N6](projects/PRJ-019-plataforma-empresarial/README.md) | Python | Multi-tenant · on-prem · VPC | PRJ-019 | — |
| `PRJ-020` | Projeto | [Vue e Angular N7](projects/PRJ-020-vue-angular/README.md) | Vue 3 + Angular 18 | Frontend | PRJ-020 | — |
| `PRJ-021` | Projeto | [OpenClaw local](projects/PRJ-021-openclaw-lab/README.md) | OpenClaw + Ollama | Coding tools | PRJ-021 | — |
| `PRJ-023` | Projeto | [Microsservicos locais](projects/PRJ-023-microsservicos/README.md) | Python HTTP | Microsservicos | PRJ-023 | — |
| `PRJ-024` | Projeto | [Funcao local](projects/PRJ-024-serverless-local/README.md) | Python | Serverless local | PRJ-024 | — |
| `PRJ-015-QT-001` | Quick-tool | [Intencao de voz](quick-tools/PRJ-015-QT-001-voice-intent/README.md) | Python | Voz | PRJ-015 | — |
| `PRJ-018-QT-001` | Quick-tool | [Fila offline](quick-tools/PRJ-018-QT-001-offline-queue/README.md) | Python | Edge | PRJ-018 | — |
| `PRJ-026` | Projeto | [SQS no LocalStack](projects/PRJ-026-sqs-lab/README.md) | Python + LocalStack | Filas | PRJ-026 | emulador AWS |
| `PRJ-027` | Projeto | [DynamoDB no LocalStack](projects/PRJ-027-dynamodb-lab/README.md) | Python + LocalStack | AWS emulado | PRJ-027 | emulador AWS |
| `PRJ-015-QT-002` | Quick-tool | [Intencao de voz poliglota](quick-tools/PRJ-015-QT-002-voice-intent-polyglot/README.md) | Node + Go + Java + .NET | Voz | PRJ-015 | — |
| `PRJ-036` | Projeto | [A2A HTTP local](projects/PRJ-036-a2a-http/README.md) | Python HTTP | Multiagente A2A | PRJ-036 | — |
| `PRJ-037` | Projeto | [Bind local](projects/PRJ-037-bind-local/README.md) | Python HTTP | On-prem · VPC local | PRJ-037 | — |
| `PRJ-038` | Projeto | [Experimento A/B](projects/PRJ-038-experimento-ab/README.md) | Python + NumPyro | FDDS · CUPED · Bayes | PRJ-038 | — |
| `PRJ-039` | Projeto | [Caso FDE integrado](projects/PRJ-039-caso-fde-integrado/README.md) | Python + FastMCP + kind + OTel | Legado · streaming · MCP · evals | PRJ-039 | — |
| `PRJ-040` | Projeto | [Entrada multi-tenant](projects/PRJ-040-intake-multitenant/README.md) | Python | Multi-tenant · filas | PRJ-040 | — |
| `PRJ-041` | Projeto | [Gate de evals](projects/PRJ-041-gate-evals/README.md) | Python | Evals · deploy | PRJ-041 | — |
| `PRJ-042` | Projeto | [Supervisor A2A](projects/PRJ-042-a2a-supervisor/README.md) | Python | A2A · HITL · trajetoria | PRJ-042 | — |
| `PRJ-043` | Projeto | [RAG hibrido](projects/PRJ-043-rag-hibrido/README.md) | Python + FastMCP + MiniLM | BM25 · embedding · groundedness | PRJ-043 | — |
| `PRJ-043-recall` | Evidencia | [Recall MiniLM](projects/PRJ-043-rag-hibrido/docs/recall.md) | sentence-transformers | Recall@k | PRJ-043 | — |
| `PRJ-047` | Projeto | [Kafka .NET e Java](projects/PRJ-047-kafka-dotnet-java/README.md) | ASP.NET + Spring Boot | Kafka · contrato | PRJ-047 | — |
| `PRJ-048` | Projeto | [Serverless LocalStack](projects/PRJ-048-serverless-localstack/README.md) | Terraform + Lambda | API Gateway · SQS · DLQ | PRJ-048 | emulador AWS |
| `PRJ-049` | Projeto | [Redator Rust](projects/PRJ-049-rust-pii/README.md) | Rust | PII · benchmark | PRJ-049 | — |
| `PRJ-050` | Projeto | [dbt DuckDB](projects/PRJ-050-dbt-duckdb/README.md) | dbt + DuckDB | Warehouse simulado · status | PRJ-050 | — |
| `PRJ-051` | Projeto | [Redator HTTP](projects/PRJ-051-rust-http/README.md) | Python + Rust | HTTP local | PRJ-051 | — |
| `PRJ-055` | Projeto | [Evento redigido](projects/PRJ-055-redact-kafka/README.md) | Rust + Redpanda | PII · Kafka | PRJ-055 | — |
| `PRJ-056` | Projeto | [Consumo redigido](projects/PRJ-056-consumers-redacted/README.md) | .NET + Java | Kafka · PII | PRJ-056 | — |
| `PRJ-057` | Projeto | [Caso redigido na Lambda](projects/PRJ-057-redact-lambda/README.md) | Rust + Lambda | PII · LocalStack · nota | PRJ-057 | emulador AWS |
| `PRJ-059` | Projeto | [Notas redigidas no dbt](projects/PRJ-059-dbt-redacted/README.md) | dbt + DynamoDB | Warehouse · PII | PRJ-059 | emulador AWS |
| `PRJ-061` | Projeto | [Whisper e WER](projects/PRJ-061-whisper-wer/README.md) | faster-whisper | STT · WER | PRJ-061 | — |
| `PRJ-062` | Projeto | [Next.js e Keycloak](projects/PRJ-062-next-keycloak/README.md) | Next.js + Go | OIDC · RLS | PRJ-062 | Keycloak local |
| `PRJ-063` | Projeto | [Serie temporal](projects/PRJ-063-serie-temporal/README.md) | Python + scikit-learn | FDDS · backtest · P50/P90 | PRJ-063 | — |
| `PRJ-065` | Projeto | [Experimento completo](projects/PRJ-065-experimento-completo/README.md) | Python | FDDS · poder · bootstrap | PRJ-065 | — |
| `PRJ-066` | Projeto | [Uplift comparavel](projects/PRJ-066-uplift-comparavel/README.md) | Python + scikit-learn | FDDS · Qini · politica | PRJ-066 | — |
| `PRJ-067` | Projeto | [Causal observacional](projects/PRJ-067-causal-observacional/README.md) | Python + scikit-learn | FDDS · PSM · DiD | PRJ-067 | — |
| `PRJ-068` | Projeto | [Decisao de credito](projects/PRJ-068-credito-decisao/README.md) | Python + SHAP | FDDS · credito · threshold | PRJ-068 | — |
| `PRJ-069` | Projeto | [Previsao e sobrevivencia](projects/PRJ-069-previsao-sobrevivencia/README.md) | Python + scikit-learn | FDDS · quantil · Kaplan-Meier | PRJ-069 | — |
| `PRJ-070` | Projeto | [MLflow local](projects/PRJ-070-mlflow-local/README.md) | Python + MLflow | FDDS · PSI · champion | PRJ-070 | — |
| `PRJ-071` | Projeto | [Warehouse do cliente](projects/PRJ-071-warehouse-cliente/README.md) | DuckDB + Redpanda | FDDS · qualidade · safras | PRJ-071 | — |
| `PRJ-072` | Projeto | [Engajamento FDDS](projects/PRJ-072-engajamento-fdds/README.md) | Python | FDDS · baseline · POV | PRJ-072 | — |
| `PRJ-073` | Projeto | [Lacunas FDDS](projects/PRJ-073-lacunas-fdds/README.md) | Pandas + Polars | FDDS · desenho · ROI | PRJ-073 | — |
| `PRJ-044` | Projeto | [Go React RLS](projects/PRJ-044-go-react-rls/README.md) | Go + React + Postgres | SSE · RLS · Helm · kind | PRJ-044 | — |
| `PRJ-045` | Projeto | [Churn e uplift](projects/PRJ-045-churn-uplift/README.md) | Python + scikit-learn | FDDS · T-Learner · drift | PRJ-045 | — |

## Mapas

A ordem de estudo e de revisao esta em [`maps/README.md`](maps/README.md).


| Arquivo | Conteúdo |
| --- | --- |
| [`maps/fde-roadmap-visual.excalidraw`](maps/fde-roadmap-visual.excalidraw) | Mapa visual do roadmap FDE com seções, tópicos e subtópicos |
| [`maps/fde-audit-map.excalidraw`](maps/fde-audit-map.excalidraw) | Mapa de auditoria do roadmap |
| [`maps/fde-asis-tobe-lastmile.excalidraw`](maps/fde-asis-tobe-lastmile.excalidraw) | AS-IS → Last-Mile → Deploy (VPC do cliente × plataforma) → TO-BE |
| [`maps/roadmap-coverage.md`](maps/roadmap-coverage.md) | 94 itens do roadmap e a secao de nivel 2 |
| [`maps/README.md`](maps/README.md) | Trilha de estudo e ordem de revisao dos PRs |
| [`maps/roadmap-fdds.md`](maps/roadmap-fdds.md) | Checklist FDDS com baseline e cobertura |
| [`maps/roadmap-fdds-coverage.md`](maps/roadmap-fdds-coverage.md) | 96 itens FDDS e o status de cobertura |
