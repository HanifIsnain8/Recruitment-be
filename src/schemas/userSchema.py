from pydantic import BaseModel, EmailStr
from typing import Optional
from enum import Enum
from datetime import datetime, date
from src.schemas.profileSchema import ProfileDataLite, ProfileBase

class Role(str, Enum):
    ADMIN = "ADMIN"
    APPLICANT = "APPLICANT"
    EMPLOYEE = "EMPLOYEE"

class DepartmentLite(BaseModel):
    departmentId: str
    departmentName: str

    class Config:
        from_attributes = True

class PositionLite(BaseModel):
    positionId: str
    positionName: str

    class Config:
        from_attributes = True

class EmployeeLite(BaseModel):
    employeeId: int
    joinDate: date
    employmentType: str
    department: DepartmentLite
    position: PositionLite

    class Config:
        from_attributes = True

class UserPublic(BaseModel):
    userId: str
    username: str
    email: EmailStr
    role: Role
    profile: Optional[ProfileBase] = None
    employee: Optional[EmployeeLite] = None

    class Config:
        from_attributes = True

class UserBase(BaseModel):
    userId: str
    username: str
    email: EmailStr
    role: Role
    profile: Optional[ProfileBase] = None
    employee: Optional[EmployeeLite] = None

    class Config:
        from_attributes = True

class UserUpdate(BaseModel):
    username: Optional[str] = None
    fullName: Optional[str] = None
    address: Optional[str] = None
    phoneNumber: Optional[str] = None

    class Config:
        from_attributes = True

class UserData(UserBase):
    isVerified: bool
    createdAt: datetime
    updatedAt: datetime

    class Config:
        from_attributes = True

class UserWithProfile(BaseModel):
    userId: str
    email: str
    profile: Optional[ProfileDataLite] = None

    class Config:
        from_attributes = True