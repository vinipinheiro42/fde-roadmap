# Execucao de STT

- Sintese: `espeak-ng -w /tmp/hello.wav "ola, quero contestar a compra"`
- Duracao do wav: 2,31 s
- Modelo: faster-whisper `tiny`, CPU, int8
- Transcricao obtida: `O que eu vou contestar a comprar?`

A palavra `contestar` permaneceu, entao o agente ainda classifica `contestacao`. A frase nao e fiel ao audio.
