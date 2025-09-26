from fastapi import APIRouter, Depends,status, Query
from typing import Union
from src.schemas.authSchema import RegisterRequest, RegisterResponse,LoginRequest, LoginResponse, resendRequest
from src.controllers.authController import authController

router = APIRouter(prefix="/api/auth", tags=["Auth"])

@router.post("/register", response_model=RegisterResponse, status_code=status.HTTP_201_CREATED)
async def register(data: RegisterRequest):
    return await authController.register(data)
@router.post("/login", response_model=LoginResponse, status_code=status.HTTP_200_OK)
async def login(data: LoginRequest):
    return await authController.login(data)
@router.get("/verify-email/{token}", status_code=status.HTTP_202_ACCEPTED)
async def verify_email(token):
    return await authController.verify_email(token)        
@router.post("/resend-verification-email", status_code=status.HTTP_200_OK)
async def resend_verification_email(data: resendRequest):
    return await authController.resend_verification_email(data.email)