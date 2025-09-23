from pydantic import BaseModel, EmailStr
from typing import Optional
from enum import Enum

class Role(str, Enum):
    ADMIN = "ADMIN"
    USER = "USER"

class UserPublic(BaseModel):
    id: str
    username: str
    email: EmailStr
    role: Role
    fullname: Optional[str] = None
    photoUrl: Optional[str] = None
    address: Optional[str] = None
    phoneNumber: Optional[str] = None

    class Config:
        from_attributes = True
