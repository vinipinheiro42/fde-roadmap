# Labs locais

Executado neste ciclo, sem conta paga.

## Ferramentas de codigo

- OpenCode v2.7.0: `opencode run --auto "responda apenas: ok"` respondeu `ok` com o modelo gratuito `opencode/big-pickle`.
- Grok Build: este ciclo leu o repositorio, editou arquivos e rodou testes a partir desta sessao.
- Claude Code 2.1.358, Codex CLI 0.180.0 e Gemini CLI 0.74.1 instalaram. A chamada falhou por falta de login ou chave. Nao houve sessao de codigo.
- OpenClaw 2026.12.26: a primeira chamada parou sem modelo. Depois, com Ollama e o GGUF `Qwen2.5-0.5B-Instruct`, `openclaw agent --local --model ollama/qwen-local` respondeu `OK, I understand your turn. Let me continue it.` O pedido era `responda apenas: ok`.

## Nuvem emulada

- AWS: LocalStack 4.3. Bucket `fde-lab`, objeto `hello.txt` e fila `fde-alerts`. Nao e conta AWS.
- GCP: fake-gcs-server. Bucket `fde-lab` no projeto `fde-lab`. Nao e conta GCP.
- Azure: Azurite. Container `fdelab` e blob `hello.txt`. Nao e conta Azure.
