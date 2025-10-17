from pydantic import BaseModel, EmailStr
from typing import Optional
from enum import Enum

class Role(str, Enum):
    ADMIN = "ADMIN"
    USER = "USER"

class UserPublic(BaseModel):
    userId: str
    username: str
    email: EmailStr
    role: Role
    fullName: Optional[str] = None
    photoUrl: Optional[str] = "https://res.cloudinary.com/dzjltvftq/image/upload/v1749689234/user-front-side-with-white-background_svbkoc.jpg"
    address: Optional[str] = None
    phoneNumber: Optional[str] = None

    class Config:
        from_attributes = True
