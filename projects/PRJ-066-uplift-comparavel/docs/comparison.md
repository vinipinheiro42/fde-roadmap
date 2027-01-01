# Comparacao

800 linhas sinteticas.

| Modelo | Uplift medio | AUUC | Qini | Lift do 1o decil | Fatia tratada |
| --- | --- | --- | --- | --- | --- |
| S-Learner | 0.091 | 28.056 | -1.785 | 0.123 | 0.000 |
| X-Learner | 0.099 | 169.160 | 139.318 | 1.000 | 0.432 |
| Floresta | 0.098 | 99.407 | 69.566 | 0.623 | 0.495 |

O S-Learner ficou com Qini negativo e a politica nao tratou ninguem, porque `0.091 * 10` nao passa o custo 1.2. O X-Learner teve o maior AUUC nesta amostra.
