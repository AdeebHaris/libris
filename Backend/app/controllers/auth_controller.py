from fastapi import HTTPException
from sqlalchemy.orm import Session
from jose import jwt
from datetime import datetime, timedelta
from passlib.context import CryptContext
from app.repository import user_repository
from app.schemas.user import UserSignup, UserLogin, UserUpdate
import os

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
SECRET_KEY = os.getenv("SECRET_KEY", "fallback_secret")
ALGORITHM = os.getenv("ALGORITHM", "HS256")
EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", 60))

def signup(data: UserSignup, db: Session):
    if user_repository.get_user_by_name(db, data.name):
        raise HTTPException(status_code=400, detail="Username already taken")
    if user_repository.get_user_by_email(db, data.email):
        raise HTTPException(status_code=400, detail="Email already registered")
    return user_repository.create_user(db, data)

def login(data: UserLogin, db: Session):
    user = user_repository.get_user_by_name(db, data.name)
    if not user or not pwd_context.verify(data.password, user.hashed_password):
        raise HTTPException(status_code=401, detail="Invalid name or password")
    token = jwt.encode(
        {"sub": str(user.id), "exp": datetime.utcnow() + timedelta(minutes=EXPIRE_MINUTES)},
        SECRET_KEY,
        algorithm=ALGORITHM
    )
    return {"access_token": token, "token_type": "bearer"}

def get_user(current_user):
    return current_user

def update_user(current_user, changes, db:Session):
    if changes.email:
        existing = user_repository.get_user_by_email(db, changes.email)
        if existing and existing.id != current_user.id:
            raise HTTPException(status_code=400, detail="Email already registered by another user")
    if changes.name:
        existing = user_repository.get_user_by_name(db, changes.name)
        if existing and existing.id != current_user.id:
            raise HTTPException(status_code=400, detail="Username already taken")
            
    updated = user_repository.update_user(db, current_user.id, changes)
    if not updated:
        raise HTTPException(status_code=404, detail = "User not found")
    return updated

def delete_user(current_user, db: Session):
    success = user_repository.delete_user(db, current_user.id)
    if not success:
        raise HTTPException(status_code=404, detail="User not found")
    return {"message": "Account Deleted Successfully"}