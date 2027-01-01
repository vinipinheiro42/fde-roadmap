# PRJ-013 — Portal full stack (N1)

Portal de laboratorio para o atendente ver contestacoes sinteticas.

- Node serve `GET /api/cases`
- React renderiza a lista no servidor
- Vue renderiza a mesma lista no servidor

O codigo TypeScript do servidor esta em `server.ts`. O teste roda a versao compilada ou, se o teste usar `server.js`, a compilacao precisa existir. O browser nao foi aberto.

## Como rodar

```bash
npm install react@18.3.1 react-dom@18.3.1 vue@3.5.13 typescript@5.6.3
npx tsc --module commonjs --target es2020 server.ts
node portal.test.js
```
