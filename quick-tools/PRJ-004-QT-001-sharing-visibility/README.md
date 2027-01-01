# PRJ-004-QT-001 — Modelo de sharing e visibilidade

Papel, hierarquia, regra de carteira e permissao por campo em Postgres.

## Como funciona

`visible_customers` carrega o usuario no banco e devolve so os campos do papel. O modo `service` usa `svc_agent`, com privilegio minimo. O modo `user_context` usa o funcionario.

## Como rodar

```bash
python3 -m pytest -v
```

Precisa de Postgres em `DATABASE_URL`. Laboratorio: `postgresql://fde:fde@127.0.0.1:5432/sharing`.
