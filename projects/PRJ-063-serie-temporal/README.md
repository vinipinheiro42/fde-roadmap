# PRJ-063 — Serie temporal com backtest

Serie sintetica de 180 dias. O modelo e Ridge com 7 defasagens.

`TimeSeriesSplit` com 4 folds mede o MAE. Os intervalos usam os residuos do treino: P50 e o quantil 0.50, P90 e o quantil 0.90 somados a previsao.

Os numeros desta execucao ficam em `docs/backtest.json`. Nao e uma serie de producao.
