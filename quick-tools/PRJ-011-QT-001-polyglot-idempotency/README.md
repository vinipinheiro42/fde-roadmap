# PRJ-011-QT-001 — Idempotencia poliglota

A mesma regra, chave repetida nao gera segundo efeito, em Python, Node, TypeScript, Go, Java, Rust e .NET.

```bash
python3 -m pytest -q python
node node/idempotency.test.js
npx --yes typescript@5.6.3 --module commonjs typescript/idempotency.ts && node typescript/idempotency.js
(cd go && go run .)
(cd java && javac Idempotency.java && java Idempotency)
rustc rust/main.rs -o /tmp/idem-rs && /tmp/idem-rs
dotnet run --project dotnet/idempotency.csproj
```
