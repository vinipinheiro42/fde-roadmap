"""Monta o perfil unificado e a visao do agente."""

from __future__ import annotations

from typing import Dict, List


RESTRICTED = {"email", "phone"}


def build_profiles(groups: Dict[str, List[dict]]) -> List[dict]:
    profiles = []
    for phone, members in groups.items():
        emails = sorted({m["email"] for m in members})
        names = sorted({m["full_name"] for m in members})
        profiles.append(
            {
                "profile_id": f"P-{phone[-4:]}",
                "full_name": names[0],
                "emails": emails,
                "phone": phone,
                "sources": sorted({m["source"] for m in members}),
                "record_count": len(members),
            }
        )
    return profiles


def agent_view(profile: dict, role: str) -> dict:
    view = {"profile_id": profile["profile_id"], "full_name": profile["full_name"], "sources": profile["sources"]}
    if role == "supervisor":
        view["emails"] = profile["emails"]
        view["phone"] = profile["phone"]
    return view
