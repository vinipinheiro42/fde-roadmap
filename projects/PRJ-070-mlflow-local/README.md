# PRJ-070 — MLflow local

Dois clientes ficticios, `banco-lab` e `credor-lab`, tem modelos registrados no MLflow local.

O laboratorio compara champion e challenger, promove o de maior AUC, registra rollback para o champion, mede PSI e AUC depois de inverter o sinal do efeito, e serve a probabilidade em `127.0.0.1:8100`.

Nao ha servidor MLflow remoto. Os numeros ficam em `docs/metrics.json`.
