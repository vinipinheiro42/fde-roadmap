"""Entrada multi-tenant: o evento so entra na fila do proprio tenant."""

from __future__ import annotations

TENANTS = {"banco-lab", "seguradora-lab"}


class Intake:
    def __init__(self):
        self.queues = {tenant: [] for tenant in TENANTS}

    def accept(self, tenant: str, event_id: str) -> str:
        if tenant not in TENANTS:
            return "tenant_desconhecido"
        queue = self.queues[tenant]
        if event_id in queue:
            return "duplicado"
        queue.append(event_id)
        return "aceito"

    def drain(self, tenant: str) -> list[str]:
        if tenant not in TENANTS:
            raise KeyError(tenant)
        items = list(self.queues[tenant])
        self.queues[tenant] = []
        return items
