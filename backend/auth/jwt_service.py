"""
JWT issuing + verification. Uses a symmetric secret from env
(JWT_SECRET) — fine for a single-backend demo; if this ever runs
behind multiple instances, keep the secret identical across them.
"""

import os
import time

import jwt

JWT_SECRET = os.getenv("JWT_SECRET", "pace-dev-secret-change-me")
JWT_ALGORITHM = "HS256"
JWT_EXPIRY_SECONDS = 60 * 60 * 24 * 7  # 7 days


def create_token(user_id: int, email: str, role: str) -> str:
    payload = {
        "sub": str(user_id),
        "email": email,
        "role": role,
        "iat": int(time.time()),
        "exp": int(time.time()) + JWT_EXPIRY_SECONDS,
    }
    return jwt.encode(payload, JWT_SECRET, algorithm=JWT_ALGORITHM)


def decode_token(token: str) -> dict:
    return jwt.decode(token, JWT_SECRET, algorithms=[JWT_ALGORITHM])
