# Cobertura do roadmap FDDS

Lista dos 96 itens. `coberto` significa que o repositorio tem artefato e teste ou saida de execucao. `parcial` e recorte incompleto. `aberto` ainda nao foi trabalhado.

Os status `coberto` do levantamento foram conferidos contra os arquivos do repositorio em 2027-01-01. Nenhum precisou ser rebaixado.

| # | Item | Status | Evidencia |
| --- | --- | --- | --- |
| 1 | Definição do papel FDDS | parcial | PRJ-002 `docs/fde-role.md` descreve o papel FDE, não o FDDS. |
| 2 | Diferença entre FDDS, FDE e DS de produto | aberto |  |
| 3 | Trabalho embarcado no cliente | coberto | PRJ-004 `docs/embedded-journal.md`. |
| 4 | Reformular o problema | parcial | PRJ-002 `discovery/delta.md` identifica a lacuna entre o produto e a necessidade do cliente. |
| 5 | Discovery de fluxos, dados e dores do cliente | coberto | PRJ-002 `discovery/` e quick-tool PRJ-002-QT-003 discovery-delta-kit. |
| 6 | Levantamento e priorização das fontes de dados do cliente | parcial | PRJ-006 harmoniza quatro fontes de um varejo fictício; não há priorização por viabilidade, valor e esforço. |
| 7 | Critérios de sucesso e métrica combinados antes de começar | coberto | PRJ-002 `discovery/success-criteria.md`, com critério e forma de medir. |
| 8 | Baseline antes da intervenção | parcial | PRJ-010-QT-008 calcula baseline de atendimento com premissa declarada, sem série histórica. |
| 9 | Escopo, sequência e trade-off entre escopo, velocidade e qualidade | coberto | PRJ-002 `docs/scope-tradeoffs.md` e manifesto de escopo. |
| 10 | Proof of Value com prazo curto | aberto | Não há documento de Proof of Value no `fde-roadmap`. |
| 11 | Python para ciência de dados | coberto | PRJ-038, PRJ-045 e PRJ-063 em Python com NumPy e scikit-learn. |
| 12 | SQL analítico | coberto | SQL com RLS e `hackathon/sql_dates.sql`; modelos SQL do dbt no PRJ-050. |
| 13 | Pandas e Polars | aberto | Os projetos FDDS do repositório usam NumPy puro. |
| 14 | Código que outras pessoas conseguem rodar | coberto | O CI do repositório executa os testes dos projetos. |
| 15 | Git e versionamento de análise | coberto | Histórico do repositório. |
| 16 | Estatística aplicada e distribuições | parcial | PRJ-038 estima o lift, mas não há material de fundamentos estatísticos. |
| 17 | Testes de hipótese | coberto |  PRJ-065: teste Z de duas proporcoes, p-valor 0.133 |
| 18 | Intervalos de confiança e bootstrap | coberto |  PRJ-065: bootstrap IC 95% de -0.0075 a 0.0746 |
| 19 | Tamanho de amostra, poder e efeito mínimo detectável | coberto |  PRJ-065: 670 por braco para detectar 0.16 contra 0.22 |
| 20 | Métodos bayesianos | coberto | PRJ-038 estima a posterior do lift com NumPyro NUTS; PRJ-005-QT-003 usa escore Beta-Binomial; PRJ-007-QT-006 compara leitura Beta simples. |
| 21 | Visualização de resultados | aberto | Não há gráficos nos projetos FDDS; as saídas são tabelas Markdown e JSON. |
| 22 | Diagnóstico de qualidade de dados | parcial | Testes dbt de unicidade, não nulo e valores aceitos no PRJ-050 e `no_card_digits` no PRJ-059; sem relatório de completude, acurácia e pontualidade. |
| 23 | Limpeza, normalização e harmonização | coberto | PRJ-006 ingestão e harmonização. |
| 24 | Reconciliação e matching de registros entre sistemas | coberto | PRJ-006 resolução de identidade pelo telefone. |
| 25 | Modelagem analítica, staging e marts | coberto | PRJ-050 `stg_disputes` e `mart_disputes`. |
| 26 | dbt e testes de dados | coberto | PRJ-050, PRJ-052, PRJ-054, PRJ-059 e PRJ-060, dbt com DuckDB. |
| 27 | Dicionário de dados e documentação técnica para o cliente | parcial | READMEs e runbook do PRJ-002; sem dicionário de dados. |
| 28 | Databricks, Unity Catalog e Feature Store | aberto | Nenhum projeto executa Databricks; tudo é local. |
| 29 | Spark e PySpark | coberto | PRJ-010-QT-001 PySpark local. |
| 30 | Data warehouse | parcial | DuckDB local no PRJ-006-QT-006 e no PRJ-017; não é warehouse de nuvem. |
| 31 | Snowflake | aberto | Os READMEs do PRJ-017 e do PRJ-050 dizem que Snowflake não foi usado. |
| 32 | Streaming para análise | parcial | PRJ-017 consome Redpanda com API Kafka e carrega DuckDB, com deduplicação e dead letter; Kafka gerenciado não usado. |
| 33 | Privacidade e tratamento seguro dos dados do cliente | coberto | Redação de PII no PRJ-049, PRJ-055 e PRJ-059; RLS no PRJ-004 e PRJ-044. |
| 34 | AWS para dados e ML | parcial | LocalStack no PRJ-048 e PRJ-057; não é conta real. |
| 35 | Desenho de teste A/B | coberto | PRJ-038 gera 800 usuários sintéticos com tratamento sorteado, branch `cursor/prj-038-experimento-ab-bfd8`. |
| 36 | Amostragem e estratificação | coberto |  PRJ-065: tratamento sorteado dentro de dois estratos |
| 37 | Unidade de randomização e interferência | aberto |  |
| 38 | Métrica principal, métricas secundárias e métricas de guarda | coberto |  PRJ-065: conversao como metrica principal e fraude como guarda |
| 39 | Duração do teste, peeking e parada | coberto |  PRJ-065: duas leituras; decisao so na final com Bonferroni 0.025 |
| 40 | Análise frequentista do experimento | coberto |  PRJ-065: diferenca 0.0328 com teste Z |
| 41 | CUPED e redução de variância | coberto | PRJ-038: variância caiu de 143.064 para 71.562. |
| 42 | Bootstrap no experimento | coberto |  PRJ-065: bootstrap com 2000 reamostragens |
| 43 | Análise bayesiana do experimento | coberto | PRJ-038: P(lift > 0 |
| 44 | Testes multivariados | aberto |  |
| 45 | Maturação de safra e censura à direita | aberto |  |
| 46 | Relatório de decisão do experimento | coberto | PRJ-038 `docs/decision.md`, com regra de decisão e decisão "seguir". |
| 47 | Inferência causal observacional e confundimento | coberto |  PRJ-067: diferenca ingenua 3.042 contra efeito verdadeiro 2.0 |
| 48 | Propensity score matching | coberto |  PRJ-067: pareamento por propensao, ATT 1.968 |
| 49 | Diferenças em diferenças | coberto |  PRJ-067: diferencas em diferencas, efeito 1.923 |
| 50 | Controle sintético | coberto |  PRJ-067: controle sintetico, efeito 1.550 |
| 51 | Antes e depois com holdout | coberto |  PRJ-067: antes e depois 2.577; holdout 2.234 |
| 52 | Amostra pequena ou comparação ruim | coberto |  PRJ-067: amostra de 24 linhas marcada como nao confiavel |
| 53 | Uplift com T-Learner | coberto | PRJ-045: uplift médio 0.213 em 600 linhas sintéticas, branch `cursor/prj-045-churn-uplift-bfd8`. |
| 54 | Uplift com S-Learner | coberto |  PRJ-066: S-Learner, uplift medio 0.091 |
| 55 | Uplift com X-Learner | coberto |  PRJ-066: X-Learner, AUUC 169.160 |
| 56 | Causal forest | coberto |  PRJ-066: floresta com um modelo por braco, AUUC 99.407 |
| 57 | Avaliação de uplift: curva Qini, AUUC e ganho por decis | coberto |  PRJ-066: Qini, AUUC e lift por decil |
| 58 | Incrementalidade, contrafactuais e análise de coortes | coberto |  PRJ-067: coortes high_x 2.257 e low_x 2.426 |
| 59 | Política de decisão por uplift | coberto |  PRJ-066: trata quando uplift * 10 > 1.2 |
| 60 | Análise exploratória | coberto |  PRJ-068: EDA com taxa de default 0.111 |
| 61 | Engenharia de features | coberto |  PRJ-068: renda, utilizacao, atrasos e mes |
| 62 | Baseline e comparação de modelos | coberto |  PRJ-068: PR-AUC logistica 0.228 e boosting 0.198 |
| 63 | Gradient boosting | coberto |  PRJ-068: HistGradientBoosting |
| 64 | Classes desbalanceadas e métricas adequadas | coberto |  PRJ-068: default 0.111 e PR-AUC |
| 65 | Validação temporal, fora do tempo e vazamento | coberto |  PRJ-068: validacao fora do tempo e vazamento com acuracia 1.0 |
| 66 | Segmentação e clustering | coberto |  PRJ-068: KMeans com grupos 344, 302 e 554 |
| 67 | Calibração de probabilidades | coberto | PRJ-045: tabela previsto versus observado no grupo de controle. |
| 68 | Threshold por custo e política de decisão | coberto |  PRJ-068: threshold 0.05 com custo de falso negativo 8 |
| 69 | Explicabilidade com SHAP e reason codes | coberto |  PRJ-068: SHAP medio absoluto; atrasos 0.0753 |
| 70 | Sobrevivência, churn e NPV | coberto |  PRJ-069: Kaplan-Meier no mes 6 igual a 0.797 e NPV 80.64 |
| 71 | Regressão quantílica | coberto |  PRJ-069: QuantileRegressor P50 46.848 e P90 49.089 |
| 72 | Modelo ajustado por cliente | coberto |  PRJ-070: AUC banco-lab 0.697 e credor-lab 0.742 |
| 73 | Backtest temporal | coberto | PRJ-063: MAE médio 1.066 em 4 folds, branch `cursor/prj-063-serie-temporal-bfd8`. |
| 74 | Intervalos de previsão P50 e P90 | coberto | PRJ-063: último ponto P50 46.753 e P90 48.433. |
| 75 | Cobertura e calibração do intervalo | coberto |  PRJ-069: cobertura P90 passou de 0.769 para 0.904 depois da escala 1.5 |
| 76 | Sazonalidade, tendência e baseline ingênuo | coberto |  PRJ-069: MAE Ridge 0.993 contra baseline ingenuo 1.259 |
| 77 | Previsão ligada a uma decisão de negócio | coberto |  PRJ-069: P90 49.089 acima da capacidade 48; decisao aumentar capacidade |
| 78 | Registro e versionamento de modelos | coberto |  PRJ-070: modelos registrados no MLflow local com SQLite |
| 79 | Champion e challenger, promoção e rollback | coberto |  PRJ-070: champion e challenger empataram em 0.697; rollback para champion |
| 80 | Monitoramento de drift | coberto |  PRJ-070: PSI 2.109 e AUC 0.279 depois de inverter o efeito |
| 81 | Modo sombra e rollout gradual | coberto | PRJ-007-QT-003 modo sombra, `acted` sempre falso. |
| 82 | Servir modelo por API ou no ambiente do cliente | coberto |  PRJ-070: POST local devolveu probabilidade 0.493 |
| 83 | Avaliação de features com LLM | coberto | PRJ-001-QT-006 harness com golden dataset; PRJ-041 gate de evals antes do deploy; PRJ-042 evals de trajetória. |
| 84 | RAG avaliado para perguntas sobre dados e políticas | coberto | PRJ-043 RAG híbrido com groundedness; PRJ-046 embeddings MiniLM. |
| 85 | Protótipo rápido com IA generativa e agentes | coberto | PRJ-003 agentes; PRJ-042 supervisor A2A. |
| 86 | Human-in-the-loop e governança | coberto | PRJ-042: cobrança só executa depois da aprovação; PRJ-005 aprovação humana. |
| 87 | Comunicação técnica e não técnica | coberto | PRJ-009 `docs/communication.md`. |
| 88 | Relatório executivo | coberto | PRJ-007-QT-007 `executive-report.md`, com valor, risco e decisão pedida. |
| 89 | Explicar o que os números significam e o que não significam | parcial | PRJ-038 `docs/decision.md` avisa que o resultado sintético não prova efeito em cliente real. |
| 90 | Medição de impacto, ROI e análise de valor | parcial | PRJ-007 `docs/roi.md` com premissas de laboratório. |
| 91 | Dashboards de resultado para liderança e Customer Success | parcial | Painel HTML do PRJ-007-QT-004 para agente; sem painel de resultado de engajamento. |
| 92 | Apresentar resultados a executivos | parcial | PRJ-007-QT-007 `vp-roleplay.md`, roleplay escrito. |
| 93 | Escrita técnica | coberto | READMEs, runbook e postmortem do PRJ-002. |
| 94 | Produtizar análise reutilizável entre clientes | coberto | Catálogo, PRJ-002-QT-005 e segundo cliente só com outra configuração. |
| 95 | Levar aprendizados do campo de volta ao produto | coberto | PRJ-007 `docs/feedback.md`. |
| 96 | Workshop e treinamento do time do cliente | aberto |  |
