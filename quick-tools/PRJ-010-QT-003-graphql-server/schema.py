"""Servidor GraphQL com Strawberry. O cliente pede campos e o resolver aplica o papel."""

from __future__ import annotations

import strawberry

PROFILES = {
    "P-1001": {"profile_id": "P-1001", "full_name": "Marina Lopes", "phone": "11988881001"},
}


@strawberry.type
class Profile:
    profile_id: str
    full_name: str
    phone: str | None


@strawberry.type
class Query:
    @strawberry.field
    def profile(self, profile_id: str, role: str = "attendant") -> Profile | None:
        row = PROFILES.get(profile_id)
        if row is None:
            return None
        phone = row["phone"] if role == "supervisor" else None
        return Profile(profile_id=row["profile_id"], full_name=row["full_name"], phone=phone)


schema = strawberry.Schema(query=Query)
