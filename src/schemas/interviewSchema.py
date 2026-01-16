from pydantic import BaseModel, Field
from datetime import datetime, date, time
from typing import Optional

from enum import Enum

class InterviewStatus(str, Enum):
    SCHEDULED = "SCHEDULED"
    RESCHEDULE_REQUESTED = "RESCHEDULE_REQUESTED"
    COMPLETED = "COMPLETED"
    CANCELED = "CANCELED"


class UserProfileSimple(BaseModel):
    fullName: Optional[str] = None
    phoneNumber: Optional[str] = None

    class Config:
        from_attributes = True

class UserSimple(BaseModel):
    userId: str
    username: str
    email: str
    profile: Optional[UserProfileSimple] = None

    class Config:
        from_attributes = True

class DepartmentSimple(BaseModel):
    departmentId: str
    departmentName: str

    class Config:
        from_attributes = True

class PositionSimple(BaseModel):
    positionId: str
    positionName: str

    class Config:
        from_attributes = True

class JobSimple(BaseModel):
    jobId: str
    title: str
    jobType: str
    department: DepartmentSimple
    position: PositionSimple

    class Config:
        from_attributes = True

class ApplicationSimple(BaseModel):
    applicationId: str
    applicationDate: datetime
    status: str
    user: Optional[UserSimple] = None
    job: Optional[JobSimple] = None

    class Config:
        from_attributes = True

class InterviewCreate(BaseModel):
    applicationId: str
    interviewType: str
    scheduledAt: datetime
    meetingLink: str 
    notes: Optional[str] = None

    class Config:
        from_attributes = True

class InterviewUpdate(BaseModel):
    interviewType: Optional[str] = None
    scheduledAt: Optional[datetime] = None
    meetingLink: Optional[str] = None
    notes: Optional[str] = None
    interviewStatus: Optional[InterviewStatus] = None

    class Config:
        from_attributes = True

class InterviewReview(BaseModel):
    notes: Optional[str] = None

    class Config:
        from_attributes = True


class InterviewData(BaseModel):
    interviewId: str
    interviewType: str
    interviewStatus: InterviewStatus
    scheduledAt: datetime
    meetingLink: Optional[str] = None
    notes: Optional[str] = None
    applicationId: str
    createdAt: datetime
    updatedAt: datetime

    class Config:
        from_attributes = True


class InterviewDetailData(BaseModel):
    interviewId: str
    interviewType: str
    interviewStatus: InterviewStatus
    meetingLink: str
    notes: Optional[str] = None
    scheduledAt: datetime
    applicationId: str
    application: Optional[ApplicationSimple] = None
    createdAt: datetime
    updatedAt: datetime

    class Config:
        from_attributes = True