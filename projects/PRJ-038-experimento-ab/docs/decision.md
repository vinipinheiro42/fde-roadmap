# Relatorio de decisao

Dados sinteticos, semente 7, 800 usuarios.

| Medida | Valor |
| --- | --- |
| Diferenca bruta tratamento menos controle | 4.477 |
| Diferenca CUPED | 4.311 |
| Variancia bruta | 143.064 |
| Variancia CUPED | 71.562 |
| Media posterior do lift | 4.357 |
| P(lift > 0) | 1.0 |
| IC 90% | 3.331 a 5.345 |

Decisao: **seguir**. A regra pede P(lift > 0) >= 0.95 e limite inferior do IC 90% maior que zero. As duas condicoes valeram nesta amostra sintetica.

CUPED reduziu a variancia de 143.064 para 71.562. Isso nao prova efeito em cliente real.
