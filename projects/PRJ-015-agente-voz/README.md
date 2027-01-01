# PRJ-015 — Agente de voz (N2)

Laboratorio de atendimento por voz com dados sinteticos.

1. `espeak-ng` gera um wav em portugues.
2. Whisper tiny transcreve o wav. A transcricao real ficou imprecisa: `O que eu vou contestar a comprar?`.
3. O agente classifica a intencao, redige numero de cartao e responde em texto.
4. A resposta pode ser sintetizada de novo com `espeak-ng`.

Nao ha microfone, WebRTC nem TTS neural. O teste automatizado usa texto, porque o CI nao baixa o modelo Whisper. Se o cliente fala por cima, o turno vira `barge_in`. Silencio nao gera resposta.

## Como rodar

```bash
cd projects/PRJ-015-agente-voz
PYTHONPATH=. python3 -m pytest -q
```
