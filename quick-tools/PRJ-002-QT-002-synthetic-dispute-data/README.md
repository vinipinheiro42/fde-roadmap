# PRJ-002-QT-002 — Gerador de massa sintetica de contestacao

Gera atendentes, clientes, cartoes, transacoes e contestacoes com seed fixa. Inclui caso sem contestacao, prazo vencido, fraude nao reconhecida e contestacao comercial.

## Como funciona

`random.Random(seed)` fixa valores. O prefixo do cliente (`AUR` ou `SER`) muda so os identificadores. A saida e CSV, JSON e SQLite.

## Como rodar

```bash
python3 generate.py --out /tmp/aurora --seed 42 --client banco-aurora
python3 -m pytest -v
```

Outro uso: gerar massa de um segundo emissor ficticio so mudando `--client`.
