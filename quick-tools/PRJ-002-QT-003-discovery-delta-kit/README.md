# PRJ-002-QT-003 — Kit de descoberta e Delta

Modelos de brief, notas, requisitos, criterios de sucesso e Delta. O helper confere se a pasta de descoberta esta completa.

## Como funciona

Os arquivos em `templates/` sao o ponto de partida. `kit.missing_files` lista o que falta. `kit.delta_sentence` le a frase do Delta.

## Como rodar

```bash
python3 -m pytest -v
```

Outro uso: copiar `templates/` para `projects/PRJ-00N/discovery/` no proximo cliente ficticio.
