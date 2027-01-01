# Runtime

- Postgres local aplicou `sql/schema.sql`.
- `go test` viu so `DSP-B1` para `banco-lab` e so `DSP-S1` para `seguradora-lab`.
- `GET /events?tenant=banco-lab` devolveu `data: [{"id":"DSP-B1","status":"aberta"}]`.
- O componente React renderizou `DSP-B1`.
- Terraform local gravou `applied.txt`.
- Helm instalou o release `prj044` no kind. O deployment `prj044-api` ficou `1/1`.

O pod no kind nao foi usado para consultar o Postgres do host. A consulta RLS rodou no processo local.
