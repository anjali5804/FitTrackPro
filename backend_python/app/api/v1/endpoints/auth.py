from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from pydantic import BaseModel, EmailStr
from typing import Optional
from app.db.base import get_db
from app.services.user_service import get_user_by_email, create_user, get_user
from app.services.otp_service import otp_service
from app.schemas.user import UserCreate, User
from app.core.security import create_access_token, verify_password
from app.core.config import settings
from datetime import timedelta

router = APIRouter()

class RegisterRequest(BaseModel):
    email: EmailStr
    password: str
    full_name: str

class OTPRequest(BaseModel):
    email: EmailStr

class OTPVerifyRequest(BaseModel):
    email: EmailStr
    otp: str

class LoginAfterOTPRequest(BaseModel):
    email: EmailStr

@router.post("/register")
def register_user(register_data: RegisterRequest, db: Session = Depends(get_db)):
    db_user = get_user_by_email(db, email=register_data.email)
    if db_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )
    
    user_data = UserCreate(
        email=register_data.email,
        password=register_data.password,
        full_name=register_data.full_name
    )
    db_user = create_user(db=db, user=user_data)
    
    otp = otp_service.generate_otp(register_data.email)
    otp_service.send_otp_email(register_data.email, otp)
    
    return {
        "message": "OTP sent to your email for verification",
        "email": register_data.email,
        "user_id": db_user.id
    }

@router.post("/verify-otp")
def verify_otp(verify_data: OTPVerifyRequest, db: Session = Depends(get_db)):
    if not otp_service.verify_otp(verify_data.email, verify_data.otp):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid or expired OTP"
        )
    
    db_user = get_user_by_email(db, email=verify_data.email)
    if not db_user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found. Please register first."
        )
    
    access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": db_user.email}, expires_delta=access_token_expires
    )
    
    return {
        "access_token": access_token,
        "token_type": "bearer",
        "user": {
            "id": db_user.id,
            "email": db_user.email,
            "full_name": db_user.full_name
        }
    }

@router.post("/resend-otp")
def resend_otp(request: OTPRequest):
    new_otp = otp_service.resend_otp(request.email)
    if new_otp is None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Please wait before requesting another OTP"
        )
    
    otp_service.send_otp_email(request.email, new_otp)
    return {"message": "OTP resent successfully"}

@router.post("/login")
def login(login_data: LoginAfterOTPRequest, db: Session = Depends(get_db)):
    otp = otp_service.generate_otp(login_data.email)
    otp_service.send_otp_email(login_data.email, otp)
    
    return {
        "message": "OTP sent to your email",
        "email": login_data.email
    }

@router.post("/token")
def login_for_access_token(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = get_user_by_email(db, email=form_data.username)
    if not user or not verify_password(form_data.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user.email}, expires_delta=access_token_expires
    )
    return {"access_token": access_token, "token_type": "bearer"}

@router.get("/user/{user_id}", response_model=User)
def read_user(user_id: int, db: Session = Depends(get_db)):
    db_user = get_user(db, user_id=user_id)
    if db_user is None:
        raise HTTPException(status_code=404, detail="User not found")
    return db_user
