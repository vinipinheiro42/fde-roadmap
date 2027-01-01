# Deploy no kind

Cluster `fde`, no `fde-control-plane` Ready.

- Imagem `prj039-case:latest` carregada no kind
- Deployment `prj039-case` ficou com 1 replica pronta
- A chamada de dentro do pod devolveu `{"status":"ok","case":"prj-039"}`

O curl a partir de outro pod nao concluiu a tempo. A verificacao usada foi o exec no pod da aplicacao.
