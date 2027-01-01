# Metricas da execucao

Dados sinteticos, 600 linhas, semente 11.

- Uplift medio do T-Learner: 0.213
- Fatia com uplift positivo: 1.0
- Drift sem mudanca de media: shift 0.024, `drift: false`
- Drift com media deslocada: shift 0.805, `drift: true`

Calibracao no grupo de controle:

| Faixa | Previsto | Observado | n |
| --- | --- | --- | --- |
| 0.0-0.2 | 0.147 | 0.118 | 34 |
| 0.2-0.4 | 0.312 | 0.301 | 113 |
| 0.4-0.6 | 0.495 | 0.539 | 115 |
| 0.6-0.8 | 0.673 | 0.600 | 35 |
| 0.8-1.0 | 0.827 | 0.750 | 4 |

A calibracao nao ficou perfeita. O laboratorio registra o desvio.
