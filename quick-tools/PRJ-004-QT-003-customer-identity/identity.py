"""JWT de laboratorio e verificacao de identidade do cliente."""

from __future__ import annotations

import os
from datetime import datetime, timedelta, timezone

import jwt

SECRET = os.getenv("JWT_SECRET", "lab-only-not-for-production-32b")
LAST4 = {"AUR-C001": "7766", "AUR-C002": "1122", "AUR-C003": "0002"}


def issue_token(user_id: str, role: str) -> str:
    payload = {
        "sub": user_id,
        "role": role,
        "exp": datetime.now(timezone.utc) + timedelta(hours=1),
    }
    return jwt.encode(payload, SECRET, algorithm="HS256")


def read_token(token: str) -> dict:
    return jwt.decode(token, SECRET, algorithms=["HS256"])


def verify_customer(customer_id: str, last4: str) -> bool:
    return LAST4.get(customer_id) == last4
