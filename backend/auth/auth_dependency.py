"""
FastAPI dependency: pulls the Bearer token off the request, verifies
it, and returns the user row. Any route can require a signed-in user
with `current_user: dict = Depends(get_current_user)`.
"""

from fastapi import Header, HTTPException
import jwt as pyjwt

from auth.jwt_service import decode_token
from auth.auth_repository import AuthRepository


def get_current_user(authorization: str = Header(default="")):
    if not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Missing or malformed Authorization header")

    token = authorization.removeprefix("Bearer ").strip()

    try:
        payload = decode_token(token)
    except pyjwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Session expired, please sign in again")
    except pyjwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Invalid session token")

    repo = AuthRepository()
    user = repo.get_by_id(int(payload["sub"]))
    if not user:
        raise HTTPException(status_code=401, detail="User no longer exists")

    return {
        "id": user["id"],
        "name": user["name"],
        "email": user["email"],
        "role": user["role"],
        "created_at": user["created_at"],
    }
