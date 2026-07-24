"""
Auth routes — matches the contract the frontend already calls:

    POST /api/auth/register  { name, email, password } -> { access_token, user }
    POST /api/auth/login     { email, password }        -> { access_token, user }
    GET  /api/auth/me        (Bearer token)               -> { user }
"""

from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel, EmailStr

from auth.auth_repository import AuthRepository
from auth.jwt_service import create_token
from auth.auth_dependency import get_current_user

router = APIRouter()


class RegisterRequest(BaseModel):
    name: str
    email: EmailStr
    password: str


class LoginRequest(BaseModel):
    email: EmailStr
    password: str


class UpdateNameRequest(BaseModel):
    name: str


class ChangePasswordRequest(BaseModel):
    current_password: str
    new_password: str


def _user_public(row) -> dict:
    keys = row.keys() if hasattr(row, "keys") else []
    return {
        "id": row["id"],
        "name": row["name"],
        "email": row["email"],
        "role": row["role"],
        "created_at": row["created_at"] if "created_at" in keys else None,
    }


@router.post("/auth/register")
def register(body: RegisterRequest):
    repo = AuthRepository()

    if repo.get_by_email(body.email):
        raise HTTPException(status_code=409, detail="An account with this email already exists")

    if len(body.password) < 8:
        raise HTTPException(status_code=400, detail="Password must be at least 8 characters")

    user = repo.create(body.name, body.email, body.password)
    token = create_token(user["id"], user["email"], user["role"])
    return {"access_token": token, "user": _user_public(user)}


@router.post("/auth/login")
def login(body: LoginRequest):
    repo = AuthRepository()
    user = repo.verify(body.email, body.password)

    if not user:
        raise HTTPException(status_code=401, detail="Incorrect email or password")

    token = create_token(user["id"], user["email"], user["role"])
    return {"access_token": token, "user": _user_public(user)}


@router.get("/auth/me")
def me(current_user: dict = Depends(get_current_user)):
    return {"user": current_user}


@router.put("/auth/me")
def update_me(body: UpdateNameRequest, current_user: dict = Depends(get_current_user)):
    name = body.name.strip()
    if not name:
        raise HTTPException(status_code=400, detail="Name can't be empty")
    repo = AuthRepository()
    user = repo.update_name(current_user["id"], name)
    return {"user": _user_public(user)}


@router.put("/auth/me/password")
def change_password(body: ChangePasswordRequest, current_user: dict = Depends(get_current_user)):
    if len(body.new_password) < 8:
        raise HTTPException(status_code=400, detail="New password must be at least 8 characters")
    repo = AuthRepository()
    ok = repo.update_password(current_user["id"], body.current_password, body.new_password)
    if not ok:
        raise HTTPException(status_code=400, detail="Current password is incorrect")
    return {"success": True}
