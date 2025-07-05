from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import or_

from app.models import User
from app.schema import UserCreate, UserLogin, Token
from app.core.db import get_db
from app.core.security import get_password_hash, verify_password, create_access_token

router = APIRouter()

#  Password validator function
def is_valid_password(password: str) -> bool:
    if len(password) < 8:
        return False
    if not any(c.isupper() for c in password):
        return False
    if not any(c.isdigit() for c in password):
        return False
    return True


@router.post("/register")
def register_user(data: UserCreate, db: Session = Depends(get_db)):
    existing = db.query(User).filter(
        or_(User.username == data.username, User.email == data.email)
    ).first()

    if existing:
        raise HTTPException(status_code=400, detail="Username or email already used")

    # Use the password validator
    if not is_valid_password(data.password):
        raise HTTPException(status_code=400, detail="Password too weak")

    if data.role not in ["reader", "admin"]:
        data.role = "reader"

    hashed = get_password_hash(data.password)
    new_user = User(
        username=data.username,
        email=data.email,
        hashed_password=hashed,
        role=data.role
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return {
        "username": new_user.username,
        "email": new_user.email,
        "role": new_user.role
    }


@router.post("/login", response_model=Token)
def login_user(data: UserLogin, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.username == data.username).first()

    if not user or not verify_password(data.password, user.hashed_password):
        raise HTTPException(status_code=401, detail="Wrong username or password")

    token = create_access_token({"username": user.username, "role": user.role})
    return {
        "access_token": token,
        "token_type": "bearer"
    }


@router.post("/logout")
def logout_user():
    return {"message": "You have been logged out. Token should be removed from client."}
