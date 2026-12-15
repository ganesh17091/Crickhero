from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import AdminUser
from app.security import (
    get_password_hash,
    verify_password,
    create_access_token,
    get_current_user
)
from fastapi.security import OAuth2PasswordRequestForm
from datetime import timedelta
from app.config import settings
from pydantic import BaseModel
from typing import Optional

# Create router
router = APIRouter()

# Pydantic models
class AdminLogin(BaseModel):
    username: str
    password: str

class AdminToken(BaseModel):
    access_token: str
    token_type: str

class AdminUserCreate(BaseModel):
    username: str
    password: str

class AdminUserResponse(BaseModel):
    id: str
    username: str
    created_at: str
    updated_at: str

# Admin authentication endpoints
@router.post("/login", response_model=AdminToken)
async def login_for_access_token(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):
    """Login endpoint for admin user"""
    user = authenticate_user(db, form_data.username, form_data.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    access_token_expires = timedelta(minutes=settings.access_token_expire_minutes)
    access_token = create_access_token(
        data={"sub": user.username}, expires_delta=access_token_expires
    )
    return {"access_token": access_token, "token_type": "bearer"}

@router.get("/me", response_model=AdminUserResponse)
async def read_users_me(current_user: AdminUser = Depends(get_current_user)):
    """Get current authenticated admin user"""
    return current_user

# Helper functions
def authenticate_user(db: Session, username: str, password: str) -> Optional[AdminUser]:
    """Authenticate a user by username and password"""
    user = db.query(AdminUser).filter(AdminUser.username == username).first()
    if not user:
        return None
    if not verify_password(password, user.password_hash):
        return None
    return user