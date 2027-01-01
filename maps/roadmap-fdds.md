# Roadmap Forward Deployed Data Scientist (FDDS): checklist

- Para: Luiz Vinicius Alves Pinheiro (Vini)
- Data: 2027-01-01
- Decisão de contexto: em 2027 o foco é 100% Forward Deployed Engineer (FDE) e Forward Deployed Data Scientist (FDDS).
- Formato: espelha `roadmap-fde.md` (seções, tópicos e itens com baseline), com uma coluna a mais de cobertura no repositório `fde-roadmap`.
- Repositório inspecionado: clone em `/workspace/fde-roadmap/repo`, após `git fetch origin`. Branch mais nova: `cursor/prj-064-trilha-estudo-bfd8` (commit 177593b, 2027-01-01 11:19 horário de Brasília), com `maps/roadmap-coverage.md`, `maps/README.md` e `CATALOG.md`.
- Levantamento somente leitura. Nada foi enviado ao GitHub e ninguém foi contatado.

## Como ler

- **Baseline** é o nível real do Vini, pela experiência dele, sem inflar:
  - **Domina**: uso real em projeto entregue, com resultado conhecido.
  - **Revisar**: base próxima ou uso parcial; falta praticar no formato FDDS ou mostrar evidência.
  - **Aprender do zero**: sem evidência de uso.
- **Cobertura** é o que o repositório `fde-roadmap` já tem:
  - **coberto**: há arquivo no repositório que mostra o item, com teste ou saída de execução.
  - **parcial**: há um recorte incompleto, um laboratório que só simula a ferramenta, ou um artefato de FDE que não cobre o lado de ciência de dados.
  - **aberto**: nada no repositório trata o item.
- Cobertura no repositório não muda o baseline. Um laboratório com dados sintéticos mostra que o tema foi praticado no portfólio, não que virou experiência de produção.
- Projetos fora do `fde-roadmap`, como o `messy-client-decisioning` (Credara Fintech, fictícia), aparecem só como evidência de baseline quando ajudam, e nunca contam como cobertura.

## Contagem

- Seções: 9
- Itens: 96

Baseline:

- Domina: 50
- Revisar: 38
- Aprender do zero: 8

Cobertura no `fde-roadmap`:

- coberto: 67
- parcial: 17
- aberto: 12

A contagem acima inclui o PRJ-065. O levantamento inicial era 33, 25 e 38.

## O que as vagas de FDDS pedem

Leitura das vagas listadas no anexo. O grupo FDDS coletado é pequeno, então isto é sinal, não estatística.

- **Contato direto com o cliente e discovery.** Fin/Intercom: embarcar com clientes estratégicos para entender fluxos, dados e desafios de negócio. Empirical Security: liderar discovery e priorização das fontes de dados do cliente, com trade-off de viabilidade, valor e esforço. Scale AI: entender fluxos, dores, restrições e critérios de sucesso.
- **Medir impacto com estatística.** 6sense: baseline antes do trabalho, grupo de controle, análises antes e depois e com holdout. OpenAI (Founding Data Scientist Lead, Forward Deployed Engineering): inferência causal, propensity score matching e cuidado com amostra pequena. Hightouch: explicar lift com contrafactuais, incrementalidade e análise de coortes; A/B e testes multivariados como diferencial.
- **Experimentação, causalidade e previsão como método.** Scale AI pede pensamento estatístico rigoroso em experimentação, inferência causal, desenho de métricas, previsão, segmentação e diagnóstico. Oden pede design of experiments, otimização, modelos de qualidade e falha, e séries temporais.
- **Dados do cliente.** SQL e Python aparecem em quase todas. Hightouch roda análises direto no warehouse do cliente, e cita Snowflake e Databricks como contexto. Empirical Security pede pipelines de ingestão batch e streaming e diagnóstico de qualidade de dados.
- **Modelos por cliente em produção.** 6sense Staff: calibração, threshold, backtest, promoção e rollback. Empirical Security: modelos específicos por cliente mantidos lado a lado. Oden: validar resultados em deployments reais.
- **Evals e IA generativa.** Fin/Intercom: experiência com avaliação de IA/ML, aplicações com LLM ou IA conversacional. Scale AI: frameworks de avaliação, benchmarks e human-in-the-loop. Gartner: protótipos GenAI e agênticos.
- **Comunicação com executivos e produto.** 6sense: contar a história na linguagem do cliente, para líderes de negócio. OpenAI: explicar achados complexos a líderes. Fin/Intercom: alternar entre análise profunda e enquadramento estratégico, e devolver aprendizados ao produto.
- **Comparação com as vagas de Data Scientist do mapa de stacks (107).** Busca por termo no título e na descrição: experimentos ou A/B em 48, estatística em 67, previsão ou séries temporais em 26, inferência causal em 18, métodos bayesianos em 4, uplift em 5, stakeholders ou executivos em 54. Isso reforça que estatística, experimentos e comunicação são o núcleo, e que causalidade e previsão diferenciam.

## 1. O papel FDDS e a descoberta com o cliente

### Papel e postura: baseline: **Revisar**

A base de ciência de dados é forte; o que falta é o formato embarcado com cliente externo.

- **1. Definição do papel FDDS**: baseline: **Revisar** (Ciência de dados aplicada a negócio no Santander; o papel FDDS em si é novo.): cobertura: **parcial** (PRJ-002 `docs/fde-role.md` descreve o papel FDE, não o FDDS.)
  - Cientista de dados que trabalha dentro do cliente, do discovery à entrega e à medição de impacto, e leva o que aprendeu de volta ao produto.
- **2. Diferença entre FDDS, FDE e DS de produto**: baseline: **Revisar** (Mapear a própria narrativa para cada tipo de vaga.): cobertura: **aberto**
  - FDDS pesa em SQL, estatística, experimentos, métricas e comunicação de impacto; FDE pesa em integração, deploy e operação.
- **3. Trabalho embarcado no cliente**: baseline: **Revisar** (Stakeholders internos no Santander; cliente externo pouco comprovado.): cobertura: **coberto** (PRJ-004 `docs/embedded-journal.md`.)
  - Participar da rotina do cliente, dos dados e das reuniões onde a decisão acontece.
- **4. Reformular o problema**: baseline: **Revisar** (Fin/Intercom lista como diferencial saber reformular a pergunta recebida.): cobertura: **parcial** (PRJ-002 `discovery/delta.md` identifica a lacuna entre o produto e a necessidade do cliente.)
  - Perceber quando a pergunta recebida não é a certa e propor outra.

### Discovery e escopo: baseline: **Revisar**

- **5. Discovery de fluxos, dados e dores do cliente**: baseline: **Revisar** (Discovery de negócio feito internamente; formato de entrevista com cliente a praticar.): cobertura: **coberto** (PRJ-002 `discovery/` e quick-tool PRJ-002-QT-003 discovery-delta-kit.)
- **6. Levantamento e priorização das fontes de dados do cliente**: baseline: **Domina** (Migração de ETL financeiro legado e integrações de dados no Santander e na Asset.): cobertura: **parcial** (PRJ-006 harmoniza quatro fontes de um varejo fictício; não há priorização por viabilidade, valor e esforço.)
- **7. Critérios de sucesso e métrica combinados antes de começar**: baseline: **Domina** (Teste A/B do 3DS com métrica de sucesso e fraude como métrica de segurança.): cobertura: **coberto** (PRJ-002 `discovery/success-criteria.md`, com critério e forma de medir.)
- **8. Baseline antes da intervenção**: baseline: **Revisar** (6sense pede baseline documentado por engajamento.): cobertura: **parcial** (PRJ-010-QT-008 calcula baseline de atendimento com premissa declarada, sem série histórica.)
- **9. Escopo, sequência e trade-off entre escopo, velocidade e qualidade**: baseline: **Revisar** | cobertura: **coberto** (PRJ-002 `docs/scope-tradeoffs.md` e manifesto de escopo.)
- **10. Proof of Value com prazo curto**: baseline: **Revisar** (Prova de valor rascunhada no projeto de crédito fora deste repositório.): cobertura: **aberto** (Não há documento de Proof of Value no `fde-roadmap`.)
  - Uma página: resultado principal honesto, evidências, pedido de decisão e risco.

## 2. Fundamentos de análise

### Linguagem e dados: baseline: **Domina**

- **11. Python para ciência de dados**: baseline: **Domina** (Python desde 2017; Pandas, Polars, scikit-learn.): cobertura: **coberto** (PRJ-038, PRJ-045 e PRJ-063 em Python com NumPy e scikit-learn.)
- **12. SQL analítico**: baseline: **Domina** (SQL diário em Databricks.): cobertura: **coberto** (SQL com RLS e `hackathon/sql_dates.sql`; modelos SQL do dbt no PRJ-050.)
- **13. Pandas e Polars**: baseline: **Domina** (PySpark para Arrow para Polars/Pandas na análise de safras.): cobertura: **aberto** (Os projetos FDDS do repositório usam NumPy puro.)
- **14. Código que outras pessoas conseguem rodar**: baseline: **Domina** (Padrões de CI/CD definidos para o time de Analytics e ciência de dados.): cobertura: **coberto** (O CI do repositório executa os testes dos projetos.)
- **15. Git e versionamento de análise**: baseline: **Domina** | cobertura: **coberto** (Histórico do repositório.)

### Estatística: baseline: **Domina**

- **16. Estatística aplicada e distribuições**: baseline: **Domina** (Testes de hipótese na campanha de IOF; MBA USP/ESALQ.): cobertura: **parcial** (PRJ-038 estima o lift, mas não há material de fundamentos estatísticos.)
- **17. Testes de hipótese**: baseline: **Domina** (Teste t, Mann-Whitney e teste Z na campanha de IOF.): cobertura: **coberto** (PRJ-065: teste Z de duas proporcoes, p-valor 0.133)
- **18. Intervalos de confiança e bootstrap**: baseline: **Domina** (Bootstrap com IC 95% no teste A/B do 3DS.): cobertura: **coberto** (PRJ-065: bootstrap IC 95% de -0.0075 a 0.0746)
- **19. Tamanho de amostra, poder e efeito mínimo detectável**: baseline: **Revisar** (Desenho do 3DS feito; cálculo de poder a revisar como tema próprio.): cobertura: **coberto** (PRJ-065: 670 por braco para detectar 0.16 contra 0.22)
- **20. Métodos bayesianos**: baseline: **Aprender do zero** (Lacuna declarada: sem uso em produção.): cobertura: **coberto** (PRJ-038 estima a posterior do lift com NumPyro NUTS; PRJ-005-QT-003 usa escore Beta-Binomial; PRJ-007-QT-006 compara leitura Beta simples.)
- **21. Visualização de resultados**: baseline: **Revisar** (Dashboards entregues; visualização estatística para decisão a praticar.): cobertura: **aberto** (Não há gráficos nos projetos FDDS; as saídas são tabelas Markdown e JSON.)

## 3. Dados do cliente e plataformas

### Qualidade e modelagem: baseline: **Domina**

- **22. Diagnóstico de qualidade de dados**: baseline: **Domina** (Conciliação período a período na migração do ETL financeiro.): cobertura: **parcial** (Testes dbt de unicidade, não nulo e valores aceitos no PRJ-050 e `no_card_digits` no PRJ-059; sem relatório de completude, acurácia e pontualidade.)
- **23. Limpeza, normalização e harmonização**: baseline: **Domina** | cobertura: **coberto** (PRJ-006 ingestão e harmonização.)
- **24. Reconciliação e matching de registros entre sistemas**: baseline: **Domina** | cobertura: **coberto** (PRJ-006 resolução de identidade pelo telefone.)
- **25. Modelagem analítica, staging e marts**: baseline: **Domina** (Customer 360 no programa de recompensas.): cobertura: **coberto** (PRJ-050 `stg_disputes` e `mart_disputes`.)
- **26. dbt e testes de dados**: baseline: **Revisar** (dbt a revisar, segundo o mapa de stacks.): cobertura: **coberto** (PRJ-050, PRJ-052, PRJ-054, PRJ-059 e PRJ-060, dbt com DuckDB.)
- **27. Dicionário de dados e documentação técnica para o cliente**: baseline: **Revisar** (Empirical Security pede dicionários, guias de integração e checklists de validação.): cobertura: **parcial** (READMEs e runbook do PRJ-002; sem dicionário de dados.)

### Plataformas: baseline: **Revisar**

- **28. Databricks, Unity Catalog e Feature Store**: baseline: **Domina** (Asset ETL, Feature Store, Unity Catalog, DABs.): cobertura: **aberto** (Nenhum projeto executa Databricks; tudo é local.)
- **29. Spark e PySpark**: baseline: **Domina** (PySpark com Photon.): cobertura: **coberto** (PRJ-010-QT-001 PySpark local.)
- **30. Data warehouse**: baseline: **Domina** (BigQuery no Grupo Permaneo; Databricks.): cobertura: **parcial** (DuckDB local no PRJ-006-QT-006 e no PRJ-017; não é warehouse de nuvem.)
- **31. Snowflake**: baseline: **Aprender do zero** (Lacuna declarada.): cobertura: **aberto** (Os READMEs do PRJ-017 e do PRJ-050 dizem que Snowflake não foi usado.)
- **32. Streaming para análise**: baseline: **Aprender do zero** (Kafka é lacuna; Pub/Sub no GCP é o mais próximo.): cobertura: **parcial** (PRJ-017 consome Redpanda com API Kafka e carrega DuckDB, com deduplicação e dead letter; Kafka gerenciado não usado.)
- **33. Privacidade e tratamento seguro dos dados do cliente**: baseline: **Domina** (PII mascarado com OpenTelemetry no BigQuery; RLS no PostgreSQL.): cobertura: **coberto** (Redação de PII no PRJ-049, PRJ-055 e PRJ-059; RLS no PRJ-004 e PRJ-044.)
- **34. AWS para dados e ML**: baseline: **Aprender do zero** (Sem AWS em produção.): cobertura: **parcial** (LocalStack no PRJ-048 e PRJ-057; não é conta real.)

## 4. Experimentação

### Desenho: baseline: **Domina**

- **35. Desenho de teste A/B**: baseline: **Domina** (Teste A/B do 3DS: cerca de 8% menos uso de 3DS, sem aumento de fraude.): cobertura: **coberto** (PRJ-038 gera 800 usuários sintéticos com tratamento sorteado, branch `cursor/prj-038-experimento-ab-bfd8`.)
- **36. Amostragem e estratificação**: baseline: **Domina** (Amostragem estratificada no 3DS.): cobertura: **coberto** (PRJ-065: tratamento sorteado dentro de dois estratos)
- **37. Unidade de randomização e interferência**: baseline: **Revisar** | cobertura: **aberto**
- **38. Métrica principal, métricas secundárias e métricas de guarda**: baseline: **Domina** (Fraude como métrica de segurança no 3DS.): cobertura: **coberto** (PRJ-065: conversao como metrica principal e fraude como guarda)
- **39. Duração do teste, peeking e parada**: baseline: **Revisar** | cobertura: **coberto** (PRJ-065: duas leituras; decisao so na final com Bonferroni 0.025)

### Análise: baseline: **Domina**

- **40. Análise frequentista do experimento**: baseline: **Domina** | cobertura: **coberto** (PRJ-065: diferenca 0.0328 com teste Z)
- **41. CUPED e redução de variância**: baseline: **Domina** (CUPED no 3DS.): cobertura: **coberto** (PRJ-038: variância caiu de 143.064 para 71.562.)
- **42. Bootstrap no experimento**: baseline: **Domina** (Bootstrap com IC 95% no 3DS.): cobertura: **coberto** (PRJ-065: bootstrap com 2000 reamostragens)
- **43. Análise bayesiana do experimento**: baseline: **Aprender do zero** (Lacuna declarada; o plano de estudo prevê um A/B bayesiano.): cobertura: **coberto** (PRJ-038: P(lift > 0) = 1.0, IC 90% de 3.331 a 5.345.)
- **44. Testes multivariados**: baseline: **Revisar** (Hightouch cita A/B e multivariados como diferencial.): cobertura: **aberto**
- **45. Maturação de safra e censura à direita**: baseline: **Domina** (Maturação D+30/60/90 sem censura à direita no 3DS.): cobertura: **aberto**
- **46. Relatório de decisão do experimento**: baseline: **Domina** | cobertura: **coberto** (PRJ-038 `docs/decision.md`, com regra de decisão e decisão "seguir".)

## 5. Inferência causal e uplift

### Efeito sem experimento: baseline: **Revisar**

- **47. Inferência causal observacional e confundimento**: baseline: **Revisar** (Uplift e causal forest usados; desenho observacional formal a revisar.): cobertura: **coberto** (PRJ-067: diferenca ingenua 3.042 contra efeito verdadeiro 2.0)
- **48. Propensity score matching**: baseline: **Aprender do zero** (Não aparece no histórico; pedido pela OpenAI.): cobertura: **coberto** (PRJ-067: pareamento por propensao, ATT 1.968)
- **49. Diferenças em diferenças**: baseline: **Aprender do zero** | cobertura: **coberto** (PRJ-067: diferencas em diferencas, efeito 1.923)
- **50. Controle sintético**: baseline: **Aprender do zero** | cobertura: **coberto** (PRJ-067: controle sintetico, efeito 1.550)
- **51. Antes e depois com holdout**: baseline: **Revisar** (6sense pede análises antes e depois e com holdout.): cobertura: **coberto** (PRJ-067: antes e depois 2.577; holdout 2.234)
- **52. Amostra pequena ou comparação ruim**: baseline: **Revisar** (OpenAI pede saber quando a estimativa não é confiável.): cobertura: **coberto** (PRJ-067: amostra de 24 linhas marcada como nao confiavel)

### Uplift e heterogeneidade: baseline: **Domina**

- **53. Uplift com T-Learner**: baseline: **Domina** (T/S-Learner no 3DS.): cobertura: **coberto** (PRJ-045: uplift médio 0.213 em 600 linhas sintéticas, branch `cursor/prj-045-churn-uplift-bfd8`.)
- **54. Uplift com S-Learner**: baseline: **Domina** (T/S-Learner no 3DS.): cobertura: **coberto** (PRJ-066: S-Learner, uplift medio 0.091)
- **55. Uplift com X-Learner**: baseline: **Domina** (T/X-Learner na campanha de IOF.): cobertura: **coberto** (PRJ-066: X-Learner, AUUC 169.160)
- **56. Causal forest**: baseline: **Domina** (Causal forest na campanha de IOF.): cobertura: **coberto** (PRJ-066: floresta com um modelo por braco, AUUC 99.407)
- **57. Avaliação de uplift: curva Qini, AUUC e ganho por decis**: baseline: **Revisar** | cobertura: **coberto** (PRJ-066: Qini, AUUC e lift por decil)
- **58. Incrementalidade, contrafactuais e análise de coortes**: baseline: **Revisar** (Hightouch pede explicar lift com contrafactuais e coortes.): cobertura: **coberto** (PRJ-067: coortes high_x 2.257 e low_x 2.426)
- **59. Política de decisão por uplift**: baseline: **Domina** (Efeito da autenticação por cliente no 3DS.): cobertura: **coberto** (PRJ-066: trata quando uplift * 10 > 1.2)

## 6. Modelagem preditiva e decisão

### Construção: baseline: **Domina**

- **60. Análise exploratória**: baseline: **Domina** (EDA de transações na campanha de IOF.): cobertura: **coberto** (PRJ-068: EDA com taxa de default 0.111)
- **61. Engenharia de features**: baseline: **Domina** (Features de velocidade de 1h, 24h e 7d; médias móveis de 3, 6 e 12 meses.): cobertura: **coberto** (PRJ-068: renda, utilizacao, atrasos e mes)
- **62. Baseline e comparação de modelos**: baseline: **Domina** (XGBoost contra Ridge, Lasso, ElasticNet e regressão quantílica.): cobertura: **coberto** (PRJ-068: PR-AUC logistica 0.228 e boosting 0.198)
- **63. Gradient boosting**: baseline: **Domina** (XGBoost; HistGradientBoosting no 3DS.): cobertura: **coberto** (PRJ-068: HistGradientBoosting)
- **64. Classes desbalanceadas e métricas adequadas**: baseline: **Domina** (PR-AUC, pesos de classe e recalibração, no preparo de fraude.): cobertura: **coberto** (PRJ-068: default 0.111 e PR-AUC)
- **65. Validação temporal, fora do tempo e vazamento**: baseline: **Domina** (TimeSeriesSplit com Hyperopt no 3DS.): cobertura: **coberto** (PRJ-068: validacao fora do tempo e vazamento com acuracia 1.0)
- **66. Segmentação e clustering**: baseline: **Domina** (BisectingKMeans, GMM e PCA no programa de recompensas.): cobertura: **coberto** (PRJ-068: KMeans com grupos 344, 302 e 554)

### Decisão: baseline: **Domina**

- **67. Calibração de probabilidades**: baseline: **Domina** (CalibratedClassifierCV no 3DS.): cobertura: **coberto** (PRJ-045: tabela previsto versus observado no grupo de controle.)
- **68. Threshold por custo e política de decisão**: baseline: **Domina** (Otimizador de metas P(Hit) x P(Redeem) no programa de recompensas.): cobertura: **coberto** (PRJ-068: threshold 0.05 com custo de falso negativo 8)
- **69. Explicabilidade com SHAP e reason codes**: baseline: **Domina** (SHAP TreeExplainer no programa de recompensas.): cobertura: **coberto** (PRJ-068: SHAP medio absoluto; atrasos 0.0753)
- **70. Sobrevivência, churn e NPV**: baseline: **Domina** (Simulações de sobrevivência e churn com NPV P10/P50/P90 na campanha de IOF.): cobertura: **coberto** (PRJ-069: Kaplan-Meier no mes 6 igual a 0.797 e NPV 80.64)
- **71. Regressão quantílica**: baseline: **Domina** (QuantileRegressor P50/P75 no programa de recompensas.): cobertura: **coberto** (PRJ-069: QuantileRegressor P50 46.848 e P90 49.089)
- **72. Modelo ajustado por cliente**: baseline: **Revisar** (Modelos por cliente aparecem em Empirical Security e 6sense.): cobertura: **aberto**

## 7. Previsão e séries temporais

### Previsão: baseline: **Revisar**

- **73. Backtest temporal**: baseline: **Revisar** (Validação temporal usada em classificação; previsão como entrega própria a praticar.): cobertura: **coberto** (PRJ-063: MAE médio 1.066 em 4 folds, branch `cursor/prj-063-serie-temporal-bfd8`.)
- **74. Intervalos de previsão P50 e P90**: baseline: **Domina** (Quantis P50/P75 e simulações P10/P50/P90.): cobertura: **coberto** (PRJ-063: último ponto P50 46.753 e P90 48.433.)
- **75. Cobertura e calibração do intervalo**: baseline: **Revisar** | cobertura: **coberto** (PRJ-069: cobertura P90 passou de 0.769 para 0.904 depois da escala 1.5)
- **76. Sazonalidade, tendência e baseline ingênuo**: baseline: **Revisar** | cobertura: **coberto** (PRJ-069: MAE Ridge 0.993 contra baseline ingenuo 1.259)
- **77. Previsão ligada a uma decisão de negócio**: baseline: **Revisar** | cobertura: **coberto** (PRJ-069: P90 49.089 acima da capacidade 48; decisao aumentar capacidade)

## 8. Modelos e IA em produção no cliente

### Operação de modelos: baseline: **Domina**

- **78. Registro e versionamento de modelos**: baseline: **Domina** (MLflow no Santander.): cobertura: **aberto** (MLflow não aparece nos projetos.)
- **79. Champion e challenger, promoção e rollback**: baseline: **Domina** (MLflow com Champion/Challenger.): cobertura: **parcial** (PRJ-007-QT-001 regressão de evals e gate de expansão; sem promoção de modelo.)
- **80. Monitoramento de drift**: baseline: **Domina** (Lakehouse Monitoring no 3DS.): cobertura: **parcial** (PRJ-045 alerta quando a média da feature muda mais de 0.3; sem PSI nem drift de conceito.)
- **81. Modo sombra e rollout gradual**: baseline: **Revisar** | cobertura: **coberto** (PRJ-007-QT-003 modo sombra, `acted` sempre falso.)
- **82. Servir modelo por API ou no ambiente do cliente**: baseline: **Revisar** (Deploy com DABs; ambiente do cliente a praticar.): cobertura: **parcial** (Deploy local em kind no PRJ-039 e PRJ-044, de serviços, não de modelo de ciência de dados.)

### IA generativa: baseline: **Revisar**

- **83. Avaliação de features com LLM**: baseline: **Revisar** (credit-policy-copilot: Recall@5 0.986 e abstenção F1 de 0.55 para 0.80, em projeto de portfólio.): cobertura: **coberto** (PRJ-001-QT-006 harness com golden dataset; PRJ-041 gate de evals antes do deploy; PRJ-042 evals de trajetória.)
- **84. RAG avaliado para perguntas sobre dados e políticas**: baseline: **Domina** (credit-policy-copilot com LangChain.): cobertura: **coberto** (PRJ-043 RAG híbrido com groundedness; PRJ-046 embeddings MiniLM.)
- **85. Protótipo rápido com IA generativa e agentes**: baseline: **Revisar** (Agentes no Grupo Permaneo; protótipo para cliente a praticar.): cobertura: **coberto** (PRJ-003 agentes; PRJ-042 supervisor A2A.)
- **86. Human-in-the-loop e governança**: baseline: **Revisar** | cobertura: **coberto** (PRJ-042: cobrança só executa depois da aprovação; PRJ-005 aprovação humana.)

## 9. Comunicação, valor e produto

### Comunicação e valor: baseline: **Revisar**

- **87. Comunicação técnica e não técnica**: baseline: **Revisar** (Instrutor de Data Science na Coderhouse, turmas de 20 a 40 alunos.): cobertura: **coberto** (PRJ-009 `docs/communication.md`.)
- **88. Relatório executivo**: baseline: **Revisar** | cobertura: **coberto** (PRJ-007-QT-007 `executive-report.md`, com valor, risco e decisão pedida.)
- **89. Explicar o que os números significam e o que não significam**: baseline: **Revisar** (6sense pede isso explicitamente.): cobertura: **parcial** (PRJ-038 `docs/decision.md` avisa que o resultado sintético não prova efeito em cliente real.)
- **90. Medição de impacto, ROI e análise de valor**: baseline: **Domina** (Campanha de IOF com retorno projetado de R$ 500 milhões em 10 anos, sempre apresentado como projeção.): cobertura: **parcial** (PRJ-007 `docs/roi.md` com premissas de laboratório.)
- **91. Dashboards de resultado para liderança e Customer Success**: baseline: **Revisar** | cobertura: **parcial** (Painel HTML do PRJ-007-QT-004 para agente; sem painel de resultado de engajamento.)
- **92. Apresentar resultados a executivos**: baseline: **Revisar** | cobertura: **parcial** (PRJ-007-QT-007 `vp-roleplay.md`, roleplay escrito.)
- **93. Escrita técnica**: baseline: **Domina** (Documentação e padrões de CI/CD.): cobertura: **coberto** (READMEs, runbook e postmortem do PRJ-002.)
- **94. Produtizar análise reutilizável entre clientes**: baseline: **Revisar** | cobertura: **coberto** (Catálogo, PRJ-002-QT-005 e segundo cliente só com outra configuração.)
- **95. Levar aprendizados do campo de volta ao produto**: baseline: **Revisar** | cobertura: **coberto** (PRJ-007 `docs/feedback.md`.)
- **96. Workshop e treinamento do time do cliente**: baseline: **Revisar** (Experiência de ensino na Coderhouse; workshop com cliente a praticar.): cobertura: **aberto**

## Contagem por seção

| Seção | Itens | Domina | Revisar | Aprender do zero | coberto | parcial | aberto |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1. O papel FDDS e a descoberta com o cliente | 10 | 2 | 8 | 0 | 4 | 4 | 2 |
| 2. Fundamentos de análise | 11 | 8 | 2 | 1 | 5 | 1 | 5 |
| 3. Dados do cliente e plataformas | 13 | 8 | 2 | 3 | 6 | 5 | 2 |
| 4. Experimentação | 12 | 8 | 3 | 1 | 4 | 2 | 6 |
| 5. Inferência causal e uplift | 13 | 5 | 5 | 3 | 1 | 1 | 11 |
| 6. Modelagem preditiva e decisão | 13 | 12 | 1 | 0 | 1 | 3 | 9 |
| 7. Previsão e séries temporais | 5 | 1 | 4 | 0 | 2 | 2 | 1 |
| 8. Modelos e IA em produção no cliente | 9 | 4 | 5 | 0 | 5 | 3 | 1 |
| 9. Comunicação, valor e produto | 10 | 2 | 8 | 0 | 5 | 4 | 1 |
| Total | 96 | 50 | 38 | 8 | 33 | 25 | 38 |

## Baseline proposto (resumo)

- Domina: 50
- Revisar: 38
- Aprender do zero: 8

Onde o baseline é **Domina** e a cobertura é **aberto**, o tema já é seu, mas o portfólio `fde-roadmap` ainda não mostra. São 19 itens, bons candidatos a projeto curto, porque a evidência pública fica fácil de produzir.

## Principais lacunas

Lacunas de baseline (aprender do zero):

- Métodos bayesianos, embora o PRJ-038 já tenha um laboratório com NumPyro.
- Inferência causal observacional: propensity score matching, diferenças em diferenças e controle sintético.
- Snowflake, Kafka e AWS em produção.

Lacunas de portfólio (baseline forte, sem evidência no `fde-roadmap`):

- Testes de hipótese, bootstrap e intervalos de confiança frequentistas.
- S-Learner, X-Learner, causal forest e avaliação de uplift por Qini ou AUUC.
- Comparação de modelos, gradient boosting, SHAP, clustering, threshold por custo e classes desbalanceadas.
- MLflow, maturação de safra, estratificação e Databricks.

Lacunas de formato FDDS (revisar):

- Proof of Value, baseline antes da intervenção e reformulação do problema.
- Apresentação a executivos e dashboards de resultado do engajamento.
- Modelo ajustado por cliente e previsão ligada a decisão.

## Projetos sugeridos para fechar os abertos

Todos com dados sintéticos e clientes fictícios. A ordem sobe de complexidade. Os números de projeto seguem depois do PRJ-064.

1. **FDDS-01 Experimento completo (PRJ-065 sugerido).** Estende o PRJ-038: cálculo de poder e tamanho de amostra, estratificação, métrica de guarda, teste frequentista com bootstrap, leitura sequencial contra peeking e comparação lado a lado com a posterior bayesiana. Fecha os itens 17, 18, 19, 36, 38, 39, 40 e 42.
2. **FDDS-02 Uplift comparável (PRJ-066 sugerido).** Estende o PRJ-045 com S-Learner, X-Learner e causal forest, curvas Qini e AUUC, ganho por decis e política de quem tratar com custo. Fecha os itens 54 a 57 e 59.
3. **FDDS-03 Inferência causal observacional (PRJ-067 sugerido).** Campanha sintética de um banco fictício sem randomização: propensity score matching, diferenças em diferenças, controle sintético, antes e depois com holdout, e diagnóstico de quando a amostra é pequena demais. Fecha os itens 47 a 52 e 58.
4. **FDDS-04 Modelagem de decisão de crédito (PRJ-068 sugerido).** Dados sintéticos de um credor fictício: EDA, features, regressão logística contra gradient boosting, classes desbalanceadas, calibração, SHAP, threshold por custo, clustering e checagem de vazamento com validação fora do tempo. Fecha os itens 60 a 66, 68 e 69.
5. **FDDS-05 Previsão para decisão e sobrevivência (PRJ-069 sugerido).** Estende o PRJ-063 com baseline ingênuo, correção da cobertura do intervalo, regressão quantílica, sobrevivência com Kaplan-Meier e NPV, e uma decisão de estoque ou capacidade baseada na previsão. Fecha os itens 70, 71, 75, 76 e 77.
6. **FDDS-06 ML em produção com MLflow local (PRJ-070 sugerido).** Registro de modelos, Champion e challenger, PSI e drift de conceito, promoção e rollback, modelo servido por API em contêiner e ajustado para dois clientes fictícios. Fecha os itens 72, 78, 79, 80 e 82.
7. **FDDS-07 Warehouse do cliente (PRJ-071 sugerido).** Estende o PRJ-050: relatório de qualidade de dados, dicionário de dados, análise de safras com maturação e censura, e uma versão para Snowflake em trial ou para um dialeto compatível, com DuckDB como substituto declarado. Fecha os itens 22, 27, 31 e 45, e pratica streaming do item 32.
8. **FDDS-08 Engajamento FDDS ponta a ponta (PRJ-072 sugerido).** Caso de um cliente fictício: discovery, reformulação do problema, baseline, análise, Proof of Value de uma página, dashboard de resultado, relatório executivo e roteiro de workshop. Fecha os itens 2, 8, 10, 21, 89 a 92 e 96.

## Anexo. Vagas usadas

### Vagas FDDS já coletadas

| Empresa | Vaga | Link | Observação |
| --- | --- | --- | --- |
| Fin / Intercom (Salesforce) | Senior Forward Deployed Data Scientist | https://job-boards.greenhouse.io/intercom/jobs/8508896 | São Paulo, híbrido; conferida de novo na API do Greenhouse em 2027-01-01 |
| Empirical Security | Forward Deployed Data Scientist | https://jobs.ashbyhq.com/empirical-security/99125a1c-ea07-499e-a056-5ae0848f58b7 | Ainda listada na API do Ashby em 2027-01-01 |
| Oden Technologies | Forward Deployed Data Scientist | https://jobs.ashbyhq.com/oden-technologies/48f58ffb-7cfc-49f3-8017-0d38b1774ca6 | Não aparece mais na lista atual do Ashby da Oden |
| Sitreps | Forward Deployed Data Scientist | https://job-boards.greenhouse.io/sitrepsllc/jobs/4140227009 | Texto parcial; exige cidadania americana |
| 6sense | Sr. Data Scientist, Forward-Deployed | https://boards.greenhouse.io/6sense/jobs/8304082 | Conferida na API do Greenhouse em 2027-01-01 |
| 6sense | Staff Data Scientist, Forward Deployed | https://boards.greenhouse.io/6sense/jobs/8304090 | Conferida na API do Greenhouse em 2027-01-01 |
| OpenAI | Founding Data Scientist Lead, Forward Deployed Engineering | https://jobs.ashbyhq.com/openai/795dbbc9-998d-4c9e-885a-5598553a186c | Ainda listada na API do Ashby em 2027-01-01; mede o impacto do time de FDE |
| Gartner | Lead/Director/Sr. Director Forward Deployed Data Scientist | https://wellfound.com/jobs/5419274-lead-director-sr-director-forward-deployed-data-scientist | Texto parcial |

### Vagas encontradas na busca web

| Empresa | Vaga | Link | Observação |
| --- | --- | --- | --- |
| Scale AI | Senior Forward Deployed Data Scientist/Engineer | https://scale.com/careers/4636227005 | Não está mais na lista atual do Greenhouse da Scale AI; conteúdo lido pelos trechos da busca |
| Hightouch | Forward Deployed Data Scientist / Forward Deployed Marketing Data Scientist | https://job-boards.greenhouse.io/hightouch/jobs/5718912004 | Não está mais na lista atual do Ashby da Hightouch; conteúdo lido pelos trechos da busca |

### Papéis vizinhos consultados

| Empresa | Vaga | Link | Observação |
| --- | --- | --- | --- |
| Palantir | Deployment Strategist | https://jobs.lever.co/palantir/2e193bdf-e668-49c1-ba32-66cc1aa131a4 | A Palantir não tem vaga com o título FDDS hoje; o papel vizinho é o Deployment Strategist |
| Databricks | Forward Deployed Engineer (Brasil) | https://databricks.com/company/careers/open-positions/job?gh_jid=8934111002 | Papel FDE, usado só para comparar |

### Arquivos locais lidos

- `/workspace/projetos/mapa-stacks-vagas.md` e `/workspace/projetos/mapa-stacks/groups.json`
- `/workspace/jobsearch/fdds-vagas.md`, `/workspace/jobsearch/fde-caca-2026-12-31.md`, `/workspace/jobsearch/fde-caca-2026-12-31-r2.md`
- `/workspace/jobsearch/pilha-vagas-proxima-semana.md`: sem vaga FDDS nova
- `/workspace/jobsearch/plano-de-estudo-2027-01.md`, `/workspace/jobsearch/revenuecat/preparo-entrevista.md`, `/workspace/jobsearch/mercado-livre/preparo-fraude.md`
- `/workspace/hackathons/02-fdds-decisioning/06-checklist-de-dominio.md`, como referência de temas de crédito
