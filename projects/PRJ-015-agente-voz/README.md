# PRJ-015 — Agente de voz (N2)

Laboratorio de atendimento por voz com dados sinteticos.

1. `espeak-ng` gera um wav em portugues.
2. Whisper tiny transcreve o wav. A transcricao real ficou imprecisa: `O que eu vou contestar a comprar?`.
3. O agente classifica a intencao, redige numero de cartao e responde em texto.
4. A resposta pode ser sintetizada de novo com `espeak-ng`.

O fluxo de laboratorio e: texto da sessao, resposta do agente e wav da resposta gerado com `espeak-ng`. `scripts/e2e.py` sintetiza o pedido e a resposta. A transcricao Whisper continua em `docs/stt-run.md` e nao e fiel ao audio.

Nao ha microfone, WebRTC nem TTS neural. O CI nao baixa o modelo Whisper. Se o cliente fala por cima, o turno vira `barge_in`. Silencio nao gera resposta. A sessao guarda o historico dos turnos.

## Como rodar

```bash
cd projects/PRJ-015-agente-voz
PYTHONPATH=. python3 -m pytest -q
```
