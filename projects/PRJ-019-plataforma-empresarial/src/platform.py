"""Plataforma de laboratorio: tenant, trilha e saude."""

from __future__ import annotations


TENANTS = {
    "banco-lab": {"region": "onprem", "quota": 2},
    "seguradora-lab": {"region": "vpc", "quota": 1},
}


class Platform:
    def __init__(self):
        self.audit: list[dict] = []
        self.used = {name: 0 for name in TENANTS}
        self.cases = {name: [] for name in TENANTS}

    def open_case(self, tenant: str, case_id: str) -> str:
        if tenant not in TENANTS:
            raise KeyError(tenant)
        if self.used[tenant] >= TENANTS[tenant]["quota"]:
            self.audit.append({"tenant": tenant, "case_id": case_id, "result": "quota"})
            return "quota"
        self.used[tenant] += 1
        self.cases[tenant].append(case_id)
        self.audit.append({"tenant": tenant, "case_id": case_id, "result": "accepted"})
        return "accepted"

    def list_cases(self, tenant: str) -> list[str]:
        if tenant not in TENANTS:
            raise KeyError(tenant)
        return list(self.cases[tenant])

    def health(self) -> dict:
        return {
            "status": "ok",
            "tenants": len(TENANTS),
            "events": len(self.audit),
            "regions": {name: spec["region"] for name, spec in TENANTS.items()},
        }

    def export_audit(self) -> list[dict]:
        return list(self.audit)
