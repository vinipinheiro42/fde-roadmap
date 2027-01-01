# PRJ-044 — Go, React, SSE e RLS

O servico Go le `tenant_cases` com RLS. O tenant vem de `app.tenant`. `banco-lab` ve `DSP-B1` e nao ve o caso da seguradora.

`GET /events?tenant=banco-lab` responde em SSE.

O frontend e um componente React em TypeScript. O teste renderiza so o caso do tenant.

Helm e Terraform local fazem parte do laboratorio. O registro do deploy fica em `docs/runtime.md`.
