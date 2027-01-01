# PRJ-062 — Next.js com Keycloak local

O Keycloak local emite um token com o claim `tenant=banco-lab`.

A rota Next.js `/api/cases` le o token e chama o servico Go. O Go aplica RLS e devolve so `DSP-B1`.

O login de laboratorio usa password grant. Nao e um provedor OIDC publico. A senha `lab-local` vale so neste Keycloak local.
