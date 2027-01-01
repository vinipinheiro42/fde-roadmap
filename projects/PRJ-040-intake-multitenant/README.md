# PRJ-040 — Entrada multi-tenant

Dois tenants sinteticos, `banco-lab` e `seguradora-lab`. Cada um tem a propria fila. O mesmo `event_id` pode existir nos dois, e a segunda entrada no mesmo tenant e duplicata.

Nao ha fila gerenciada. O teste usa memoria.
