# PRJ-061 — Whisper medium e WER

O laboratorio sintetiza tres frases em portugues com `espeak-ng` e transcreve com faster-whisper local.

O modelo `tiny` do PRJ-015 errou mais. O `medium` em float32 baixou o WER medio nesta execucao. Os numeros ficam em `docs/wer.json`.

O audio e sintetico. Nao ha microfone. `medium` em int8 devolveu texto vazio nesta maquina, por isso o eval usa float32.
