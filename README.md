# FDE Roadmap

Repositório vivo de estudo e prática para a trilha de **Forward Deployed Engineer (FDE)**, organizado como um kit de **Productized Consulting**: peças pequenas, testadas e reutilizáveis (*quick-tools*) que são combinadas por projeto de cliente e adaptadas para cada provedor de nuvem ou plataforma, sem recomeçar do zero.

Todo cenário aqui é **sintético** (seguradora fictícia, dados fictícios) e serve para treinar o raciocínio de FDE: diagnosticar o **Delta**, fechar a **Last-Mile Integration** e conduzir o **UAT** até o sign-off.

## Estrutura

```text
fde-roadmap/
├── README.md
├── CATALOG.md                  # Índice único: ID · Tipo · Nome · Stack · Tópico do Roadmap · Projeto · Providers
├── maps/                       # Mapas .excalidraw do roadmap e da arquitetura AS-IS → TO-BE
├── quick-tools/                # Fonte única da verdade de cada micro-ferramenta
│   ├── PRJ-001-QT-001-go-soap-rest-adapter/
│   ├── PRJ-001-QT-002-py-sql-rls-connector/
│   ├── PRJ-001-QT-003-py-pdf-rag-retriever/
│   ├── PRJ-001-QT-004-rust-pii-gateway/
│   ├── PRJ-001-QT-005-py-orchestrator-router/
│   ├── PRJ-001-QT-006-py-evals-harness/
│   ├── PRJ-001-QT-007-py-uat-runner/
│   ├── PRJ-002-QT-001-soap-legacy-simulator/
│   ├── PRJ-002-QT-002-synthetic-dispute-data/
│   ├── PRJ-002-QT-003-discovery-delta-kit/
│   ├── PRJ-002-QT-004-day2-observability/
│   ├── PRJ-002-QT-005-client-packaging/
│   ├── PRJ-003-QT-001-fastmcp-attend-server/
│   ├── PRJ-003-QT-002-subagent-router/
│   ├── PRJ-003-QT-003-model-provider-adapter/
│   ├── PRJ-003-QT-004-prompt-registry/
│   ├── PRJ-003-QT-005-testing-center-cases/
│   ├── PRJ-003-QT-006-prompt-injection-guard/
│   ├── PRJ-003-QT-007-human-approval-audit/
│   ├── PRJ-004-QT-001-sharing-visibility/
│   ├── PRJ-004-QT-002-access-test-matrix/
│   ├── PRJ-004-QT-003-customer-identity/
│   ├── PRJ-004-QT-004-idempotency-key/
│   ├── PRJ-004-QT-005-layered-integration/
│   ├── PRJ-005-QT-001-idempotent-event-log/
│   ├── PRJ-005-QT-002-async-worker/
│   ├── PRJ-005-QT-003-bayes-priority/
│   ├── PRJ-005-QT-004-local-case-store/
│   ├── PRJ-006-QT-001-ingest-harmonize/
│   ├── PRJ-006-QT-002-identity-resolution/
│   ├── PRJ-006-QT-003-unified-profile/
│   ├── PRJ-006-QT-004-access-filtered-retriever/
│   ├── PRJ-006-QT-005-pipeline-orchestrator/
│   ├── PRJ-006-QT-006-warehouse-adapter/
│   ├── PRJ-006-QT-007-graphql-profile/
│   ├── PRJ-007-QT-001-eval-regression/
│   ├── PRJ-007-QT-002-multiturn-eval/
│   ├── PRJ-007-QT-003-shadow-mode/
│   ├── PRJ-007-QT-004-agent-dashboard/
│   ├── PRJ-007-QT-005-helm-chart/
│   ├── PRJ-007-QT-006-experiment-analysis/
│   ├── PRJ-007-QT-007-roleplay-exec-kit/
│   ├── PRJ-008-QT-001-tenant-context/
│   ├── PRJ-008-QT-002-tenant-quota/
│   ├── PRJ-008-QT-003-isolation-tests/
│   ├── PRJ-008-QT-004-failover/
│   ├── PRJ-008-QT-005-ci-secret-scan/
│   ├── PRJ-009-QT-001-a2a-local/
│   ├── PRJ-009-QT-002-agent-registry/
│   ├── PRJ-009-QT-003-multi-client-config/
│   └── PRJ-009-QT-004-engagement-pack/
├── providers/                  # Receitas de infra/deploy/rede por provedor
│   ├── aws/PRJ-001-QT-001-PRV-AWS/
│   ├── gcp/PRJ-001-QT-001-PRV-GCP/
│   ├── azure/PRJ-001-QT-001-PRV-AZR/
│   ├── salesforce/PRJ-001-QT-001-PRV-SF/
│   └── salesforce/PRJ-004-QT-005-PRV-SF/
└── projects/                   # Cenários ponta a ponta que compõem os QTs (agnósticos de provedor)
    ├── PRJ-001-seguradora-lastmile/
    ├── PRJ-002-contestacao-cartao-lastmile/
    ├── PRJ-003-agente-atendimento-subagents/
    ├── PRJ-004-sharing-visibility-crm/
    ├── PRJ-005-fraude-eventos-assincronos/
    ├── PRJ-006-perfil-unificado/
    ├── PRJ-007-llmops-rollout/
    ├── PRJ-008-plataforma-multitenant/
    ├── PRJ-009-empresa-agentica/
    ├── PRJ-010-runtime-gaps/
    ├── PRJ-011-polyglot-portal/
    ├── PRJ-012-lab-runtime/
    ├── PRJ-013-portal-fullstack/
    ├── PRJ-014-local-labs/
    ├── PRJ-015-agente-voz/
    ├── PRJ-016-conectores/
    ├── PRJ-017-streaming/
    ├── PRJ-018-edge-offline/
    ├── PRJ-019-plataforma-empresarial/
    ├── PRJ-020-vue-angular/
    ├── PRJ-021-openclaw-lab/
    ├── PRJ-023-microsservicos/
    ├── PRJ-024-serverless-local/
    ├── PRJ-026-sqs-lab/
    ├── PRJ-027-dynamodb-lab/
    ├── PRJ-036-a2a-http/
    ├── PRJ-037-bind-local/
    ├── PRJ-038-experimento-ab/
    ├── PRJ-039-caso-fde-integrado/
    ├── PRJ-040-intake-multitenant/
    ├── PRJ-041-gate-evals/
    ├── PRJ-042-a2a-supervisor/
    ├── PRJ-043-rag-hibrido/
    ├── PRJ-044-go-react-rls/
    ├── PRJ-045-churn-uplift/
    ├── PRJ-047-kafka-dotnet-java/
    ├── PRJ-048-serverless-localstack/
    ├── PRJ-049-rust-pii/
    ├── PRJ-050-dbt-duckdb/
    ├── PRJ-051-rust-http/
    ├── PRJ-055-redact-kafka/
    ├── PRJ-056-consumers-redacted/
    ├── PRJ-057-redact-lambda/
    ├── PRJ-059-dbt-redacted/
    ├── PRJ-061-whisper-wer/
    ├── PRJ-062-next-keycloak/
    └── PRJ-063-serie-temporal/
```

## Convenção de IDs

| Onde | Formato | Exemplo |
| --- | --- | --- |
| Projeto | `PRJ-<nnn>-<nome>` | `PRJ-001-seguradora-lastmile` |
| Quick-tool (pasta e referência dentro do projeto) | `PRJ-<nnn>-QT-<nnn>-<nome>` | `PRJ-001-QT-001-go-soap-rest-adapter` |
| Receita por provedor | `PRJ-<nnn>-QT-<nnn>-PRV-<CLOUD>` | `providers/aws/PRJ-001-QT-001-PRV-AWS/` |

Regras:

- A numeração dos QTs **reinicia em `001` dentro de cada projeto**, por isso o prefixo `PRJ-<nnn>` faz parte do ID da quick-tool e garante unicidade no repositório inteiro.
- O projeto é **independente de provedor**: dentro de `projects/` e do `manifest.yaml` as referências usam só `PRJ-001-QT-001`, sem `PRV`.
- O provedor é um nome fixo (`PRV-AWS`, `PRV-GCP`, `PRV-AZR`, `PRV-SF`), sem numeração.
- O mesmo projeto pode ser adaptado para vários provedores; cada adaptação vive em `providers/<cloud>/`.

## Como rodar os testes

Pré-requisitos: Go 1.23+, Python 3.10+ com `pytest`, Rust estável com `cargo`.

```bash
# PRJ-001-QT-001 — Adapter Go REST→SOAP (retry/backoff, circuit breaker, idempotência)
cd quick-tools/PRJ-001-QT-001-go-soap-rest-adapter && go test -v ./...

# PRJ-001-QT-002 — Conector Python SQL parametrizado + RLS
cd quick-tools/PRJ-001-QT-002-py-sql-rls-connector && pytest -v

# PRJ-001-QT-003 — Retriever Python RAG de regras estaduais (citação + abstenção)
cd quick-tools/PRJ-001-QT-003-py-pdf-rag-retriever && pytest -v

# PRJ-001-QT-004 — Gateway Rust de redação de PII
cd quick-tools/PRJ-001-QT-004-rust-pii-gateway && cargo test && cargo build --release

# PRJ-001-QT-005 — Orquestrador & Tool Router (Semana 2)
cd quick-tools/PRJ-001-QT-005-py-orchestrator-router && pytest -v

# PRJ-001-QT-006 — Harness Automatizado de Evals + Golden Dataset (Semana 2)
cd quick-tools/PRJ-001-QT-006-py-evals-harness && python3 evals_runner.py && pytest -v

# PRJ-001-QT-007 — Runner Formal de UAT & Sign-off (Semana 2)
cd quick-tools/PRJ-001-QT-007-py-uat-runner && python3 uat_runner.py && pytest -v
```

Tudo de uma vez:

```bash
(cd quick-tools/PRJ-001-QT-001-go-soap-rest-adapter && go test ./...) && \
(cd quick-tools/PRJ-001-QT-002-py-sql-rls-connector && pytest -q) && \
(cd quick-tools/PRJ-001-QT-003-py-pdf-rag-retriever && pytest -q) && \
(cd quick-tools/PRJ-001-QT-004-rust-pii-gateway && cargo test && cargo build --release) && \
(cd quick-tools/PRJ-001-QT-005-py-orchestrator-router && pytest -q) && \
(cd quick-tools/PRJ-001-QT-006-py-evals-harness && pytest -q) && \
(cd quick-tools/PRJ-001-QT-007-py-uat-runner && pytest -q)
```

## Mapas

- [`maps/fde-roadmap-visual.excalidraw`](maps/fde-roadmap-visual.excalidraw): mapa visual do roadmap FDE.
- [`maps/fde-audit-map.excalidraw`](maps/fde-audit-map.excalidraw): mapa de auditoria do roadmap.
- [`maps/fde-asis-tobe-lastmile.excalidraw`](maps/fde-asis-tobe-lastmile.excalidraw): AS-IS (ERP legado + Postgres + PDFs), camada Last-Mile, fronteira de deploy e TO-BE.

Abra os arquivos em [excalidraw.com](https://excalidraw.com).

## Projetos

- [`PRJ-001`](projects/PRJ-001-seguradora-lastmile/README.md): seguradora ficticia, last-mile, evals e UAT.
- [`PRJ-002`](projects/PRJ-002-contestacao-cartao-lastmile/README.md): banco ficticio, contestacao de cartao, Day 2 e segundo cliente.
- [`PRJ-003`](projects/PRJ-003-agente-atendimento-subagents/README.md): agente com subagents, FastMCP e aprovacao humana.
- [`PRJ-004`](projects/PRJ-004-sharing-visibility-crm/README.md): sharing, JWT e APIs em camadas. Salesforce so como receita.
- [`PRJ-005`](projects/PRJ-005-fraude-eventos-assincronos/README.md): eventos duplicados, escore bayesiano e dossie com aprovacao.
- [`PRJ-006`](projects/PRJ-006-perfil-unificado/README.md): perfil unificado simulado, DuckDB e filtro de acesso.
- [`PRJ-007`](projects/PRJ-007-llmops-rollout/README.md): piloto em modo sombra, painel e gate de expansao.
- [`PRJ-008`](projects/PRJ-008-plataforma-multitenant/README.md): isolamento por tenant, cota, failover e varredura de segredo.
- [`PRJ-009`](projects/PRJ-009-empresa-agentica/README.md): capstone com A2A local e segundo cliente por configuracao.
- [`PRJ-010`](projects/PRJ-010-runtime-gaps/README.md): Spark local, Airflow, GraphQL, Java, vetor, replay, cache e Docker.
- [`PRJ-011`](projects/PRJ-011-polyglot-portal/README.md): idempotencia em sete linguagens e portal React.
- [`PRJ-012`](projects/PRJ-012-lab-runtime/README.md): kind, Terraform local e modelo local pequeno.
- [`PRJ-013`](projects/PRJ-013-portal-fullstack/README.md): portal N1 com Node, React e Vue.
- [`PRJ-014`](projects/PRJ-014-local-labs/README.md): OpenCode e emuladores de AWS, GCP e Azure.
- [`PRJ-015`](projects/PRJ-015-agente-voz/README.md): agente de voz N2 com STT local e transcricao imperfeita.
- [`PRJ-016`](projects/PRJ-016-conectores/README.md): conectores Java e .NET no Postgres local.
- [`PRJ-017`](projects/PRJ-017-streaming/README.md): streaming N4 com Redpanda e DuckDB no lugar de Snowflake.
- [`PRJ-018`](projects/PRJ-018-edge-offline/README.md): fila local para posto offline.
- [`PRJ-019`](projects/PRJ-019-plataforma-empresarial/README.md): plataforma N6 com tenant, cota e trilha.
- [`PRJ-020`](projects/PRJ-020-vue-angular/README.md): Vue e Angular renderizando a mesma lista.
- [`PRJ-021`](projects/PRJ-021-openclaw-lab/README.md): OpenClaw com modelo local Qwen.
- [`PRJ-023`](projects/PRJ-023-microsservicos/README.md): gateway local entre atendimento e cobranca.
- [`PRJ-024`](projects/PRJ-024-serverless-local/README.md): funcao local no formato serverless.
- Quick-tools de voz e fila offline: [`PRJ-015-QT-001`](quick-tools/PRJ-015-QT-001-voice-intent/README.md) e [`PRJ-018-QT-001`](quick-tools/PRJ-018-QT-001-offline-queue/README.md).
- [`PRJ-026`](projects/PRJ-026-sqs-lab/README.md): consumidor SQS no LocalStack.
- [`PRJ-027`](projects/PRJ-027-dynamodb-lab/README.md): tabela DynamoDB no LocalStack, com gravacao idempotente.
- [`PRJ-036`](projects/PRJ-036-a2a-http/README.md): dois agentes A2A por HTTP local.
- [`PRJ-037`](projects/PRJ-037-bind-local/README.md): processo de laboratorio escutando so em localhost.
- [`PRJ-038`](projects/PRJ-038-experimento-ab/README.md): experimento A/B sintetico com CUPED e NumPyro.
- [`PRJ-039`](projects/PRJ-039-caso-fde-integrado/README.md): caso FDE com SOAP, streaming, MCP, evals, kind e OpenTelemetry.
- [`PRJ-040`](projects/PRJ-040-intake-multitenant/README.md): fila de entrada isolada por tenant.
- [`PRJ-041`](projects/PRJ-041-gate-evals/README.md): gate que bloqueia o deploy se um eval falhar.
- [`PRJ-042`](projects/PRJ-042-a2a-supervisor/README.md): supervisor A2A com subagentes, aprovacao humana e evals de trajetoria.
- [`PRJ-043`](projects/PRJ-043-rag-hibrido/README.md): RAG hibrido com FastMCP e eval de groundedness.
- [`PRJ-044`](projects/PRJ-044-go-react-rls/README.md): Go com RLS e SSE, React, Helm no kind e Terraform local.
- [`PRJ-045`](projects/PRJ-045-churn-uplift/README.md): T-Learner, calibracao e drift em dados sinteticos.
- [`PRJ-047`](projects/PRJ-047-kafka-dotnet-java/README.md): ASP.NET e Spring Boot no mesmo topico Redpanda.
- [`PRJ-048`](projects/PRJ-048-serverless-localstack/README.md): Lambda, API Gateway, SQS e DLQ no LocalStack.
- [`PRJ-049`](projects/PRJ-049-rust-pii/README.md): redator de cartao em Rust com benchmark.
- [`PRJ-050`](projects/PRJ-050-dbt-duckdb/README.md): dbt com DuckDB no lugar de Snowflake.
- [`PRJ-051`](projects/PRJ-051-rust-http/README.md): redator Rust exposto em HTTP local.
- [`PRJ-055`](projects/PRJ-055-redact-kafka/README.md): evento com cartao redigido no Redpanda.
- [`PRJ-056`](projects/PRJ-056-consumers-redacted/README.md): .NET e Java leem o evento redigido.
- [`PRJ-057`](projects/PRJ-057-redact-lambda/README.md): caso redigido gravado pela Lambda do LocalStack.
- [`PRJ-059`](projects/PRJ-059-dbt-redacted/README.md): notas redigidas do DynamoDB carregadas no dbt.
- [`PRJ-061`](projects/PRJ-061-whisper-wer/README.md): faster-whisper medium com eval de WER.
- [`PRJ-062`](projects/PRJ-062-next-keycloak/README.md): Next.js com Keycloak local e o servico Go.
- [`PRJ-063`](projects/PRJ-063-serie-temporal/README.md): previsao de serie sintetica com backtest e intervalos.

Cobertura dos 94 itens: [`maps/roadmap-coverage.md`](maps/roadmap-coverage.md).

Trilha de estudo e ordem de revisao: [`maps/README.md`](maps/README.md).

Roadmap FDDS: [`maps/roadmap-fdds.md`](maps/roadmap-fdds.md). Cobertura: [`maps/roadmap-fdds-coverage.md`](maps/roadmap-fdds-coverage.md).

Veja o índice completo em [`CATALOG.md`](CATALOG.md).
