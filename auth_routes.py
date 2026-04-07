from fastapi import APIRouter, HTTPException
from models import UserAuth, Token
from database import db_create_user, db_get_user
from auth import hash_password, verify_password, create_token

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/register", response_model=Token)
def register(user: UserAuth):
    if db_get_user(user.username):
        raise HTTPException(status_code=400, detail="User exists")

    db_create_user(user.username, hash_password(user.password))
    return {"access_token": create_token(user.username), "token_type": "bearer"}


@router.post("/login", response_model=Token)
def login(user: UserAuth):
    hashed = db_get_user(user.username)
    if not hashed or not verify_password(user.password, hashed):
        raise HTTPException(status_code=401, detail="Invalid credentials")

    return {"access_token": create_token(user.username), "token_type": "bearer"}