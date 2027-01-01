# PRJ-007 — Rollout LLMOps de suporte

Empresa ficticia de assinaturas. O VP pede 100% de automacao. O piloto fica em modo sombra, com gate de regressao e criterio de expansao escrito antes.

Kubernetes nao foi executado. O chart Helm esta no repositorio.

## Como rodar

```bash
python3 -m pytest -q quick-tools/PRJ-007-QT-001-eval-regression
python3 -m pytest -q quick-tools/PRJ-007-QT-002-multiturn-eval
python3 -m pytest -q quick-tools/PRJ-007-QT-003-shadow-mode
python3 -m pytest -q quick-tools/PRJ-007-QT-004-agent-dashboard
python3 -m pytest -q quick-tools/PRJ-007-QT-005-helm-chart
python3 -m pytest -q quick-tools/PRJ-007-QT-006-experiment-analysis
python3 -m pytest -q quick-tools/PRJ-007-QT-007-roleplay-exec-kit
python3 -m pytest -q projects/PRJ-007-llmops-rollout/tests
```
