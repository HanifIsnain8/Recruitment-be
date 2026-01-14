from fastapi import APIRouter, status, Depends
from src.schemas.authSchema import RegisterRequest, RegisterResponse, LoginRequest, LoginResponse,VerifyEmailRequest, resendRequest, ChangePasswordRequest, ForgotPasswordRequest, ResetPasswordRequest
from src.schemas.responseSchema import SuccessResponse, ErrorResponse
from src.controllers.authController import authController
from src.middlewares.authMiddleware import getCurrentUser


router = APIRouter(prefix="/api/auth", tags=["Auth"])

@router.post(
    "/register",
    response_model=RegisterResponse,
    status_code=status.HTTP_201_CREATED,
    responses={
        201: {"model": RegisterResponse, "description": "User registered successfully"},
        409: {"model": ErrorResponse, "description": "User already exists"},
        500: {"model": ErrorResponse, "description": "Internal Server Error"},
    },
)
async def register(data: RegisterRequest):
    return await authController.register(data)

@router.post(
    "/login",
    response_model=LoginResponse,
    response_model_exclude_none=True,
    status_code=status.HTTP_200_OK,
    responses={
        200: {"model": LoginResponse, "description": "User logged in successfully"},
        401: {"model": ErrorResponse, "description": "Invalid credentials"},
        404: {"model": ErrorResponse, "description": "User not found"},
        500: {"model": ErrorResponse, "description": "Internal Server Error"},
    },
)
async def login(data: LoginRequest):
    return await authController.login(data)
    
@router.get(
    "/verify-email/{token}",
    response_model=SuccessResponse,
    status_code=status.HTTP_200_OK,
    responses={
        200: {"model": SuccessResponse, "description": "Email verified successfully"},
        400: {"model": ErrorResponse, "description": "Invalid or expired token"},
        404: {"model": ErrorResponse, "description": "User not found"},
        500: {"model": ErrorResponse, "description": "Internal Server Error"},
    },)
async def verify_email(token):
    return await authController.verify_email(token)   
         
@router.post(
    "/resend-verification-email",
    response_model=SuccessResponse,
    status_code=status.HTTP_200_OK,
    responses={
        200: {"model": SuccessResponse, "description": "Verification email resent successfully"},
        404: {"model": ErrorResponse, "description": "User not found"},
        500: {"model": ErrorResponse, "description": "Internal Server Error"},
    },)
async def resend_verification_email(data: resendRequest):
    return await authController.resend_verification_email(data.email)

@router.put(
    "/change-password",
    response_model=SuccessResponse,
    status_code=status.HTTP_200_OK,
    responses={
        200: {"model": SuccessResponse, "description": "Password changed successfully"},
        401: {"model": ErrorResponse, "description": "Unauthorized"},
        400: {"model": ErrorResponse, "description": "Old password incorrect"},
        500: {"model": ErrorResponse, "description": "Internal Server Error"},
    },
)
async def change_password(data: ChangePasswordRequest,current_user=Depends(getCurrentUser)):
    return await authController.changePassword(current_user.userId, data)

@router.post(
    "/forgot-password",
    response_model= SuccessResponse,
    status_code=status.HTTP_200_OK,
    responses={
        200: {"model": SuccessResponse, "description": "Password reset email sent successfully"},
        404: {"model": ErrorResponse, "description": "User not found"},
        500: {"model": ErrorResponse, "description": "Internal Server Error"},
    },
)
async def forgot_password(data: ForgotPasswordRequest):
    return await authController.forgotPassword(data)

@router.post(
    "/reset-password",
    response_model=SuccessResponse,
    status_code=status.HTTP_200_OK,
    responses={
        200: {"model": SuccessResponse, "description": "Password changed successfully"},
        400: {"model": ErrorResponse, "description": "Invalid or expired token"},
        404: {"model": ErrorResponse, "description": "User not found"},
        500: {"model": ErrorResponse, "description": "Internal Server Error"},
    },
)
async def reset_password(data: ResetPasswordRequest):
    return await authController.resetPassword(data)