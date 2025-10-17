from pydantic import BaseModel
from enum import Enum
from datetime import datetime
from typing import Optional, List

class JobType(str, Enum):
    FULLTIME = "FULLTIME"
    CONTRACT = "CONTRACT"
    INTERN = "INTERN"

class DepartmentBase(BaseModel):
    departmentId: str
    departmentName: str

    class Config:
        from_attributes = True

class PositionBase(BaseModel):
    positionId: str
    positionName: str

    class Config:
        from_attributes = True

class JobBase(BaseModel):
    imageUrl: str | None = None
    description: str
    jobType: JobType
    minimumEducation: str
    skills: str
    startDate: datetime
    endDate: datetime

class JobCreate(JobBase):
    departmentId: str
    positionId: str

class JobUpdate(JobBase):
    imageUrl: Optional[str] = None
    description: Optional[str] = None
    jobType: Optional[JobType] = None
    minimumEducation: Optional[str] = None
    skills: Optional[str] = None
    startDate: Optional[datetime] = None
    endDate: Optional[datetime] = None
    departmentId: Optional[str] = None
    positionId: Optional[str] = None

class JobData(JobBase):
    jobId: str
    createdAt: datetime
    updatedAt: datetime
    department: DepartmentBase
    position: PositionBase

    class Config:
        from_attributes = True
    