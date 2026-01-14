from pydantic import BaseModel, EmailStr
from src.schemas.userSchema import UserPublic

class RegisterRequest(BaseModel):
    username: str
    email: EmailStr
    password: str
    fullName: str 
    address: str 
    phoneNumber: str

class RegisterResponse(BaseModel):
    status: str = "success"
    message: str

class LoginRequest(BaseModel):
    email: EmailStr
    password: str

class LoginResponse(BaseModel):
    status: str = "success"
    message: str
    data: UserPublic
    access_token: str

class VerifyEmailRequest(BaseModel):
    token: str

class ChangePasswordRequest(BaseModel):
    oldPassword: str
    newPassword: str

class ForgotPasswordRequest(BaseModel):
    email: EmailStr

class ResetPasswordRequest(BaseModel):
    token: str
    newPassword: str

class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"

class resendRequest(BaseModel):
    email: EmailStr
