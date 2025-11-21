from pydantic import BaseModel, Field
from datetime import datetime, date, time
from typing import Optional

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
    zoomLink: str = Field(..., description="Zoom meeting link")
    interviewDate: date = Field(..., description="Interview date (YYYY-MM-DD)")
    interviewTime: time = Field(..., description="Interview time (HH:MM:SS)")
    applicationId: str = Field(..., description="Application ID")

    class Config:
        from_attributes = True

class InterviewUpdate(BaseModel):
    zoomLink: Optional[str] = Field(None, description="Zoom meeting link")
    interviewDate: Optional[date] = Field(None, description="Interview date (YYYY-MM-DD)")
    interviewTime: Optional[time] = Field(None, description="Interview time (HH:MM:SS)")

    class Config:
        from_attributes = True

class InterviewData(BaseModel):
    interviewId: str
    zoomLink: str
    interviewDate: date
    interviewTime: time
    applicationId: str
    createdAt: datetime
    updatedAt: datetime

    class Config:
        from_attributes = True

class InterviewDetailData(BaseModel):
    """Detailed interview data with application and job info"""
    interviewId: str
    zoomLink: str
    interviewDate: date
    interviewTime: time
    applicationId: str
    application: Optional[ApplicationSimple] = None
    createdAt: datetime
    updatedAt: datetime

    class Config:
        from_attributes = True
        json_schema_extra = {
            "example": {
                "interviewId": "uuid",
                "zoomLink": "https://zoom.us/j/123456789",
                "interviewDate": "2025-01-20",
                "interviewTime": "14:00:00",
                "applicationId": "uuid",
                "application": {
                    "applicationId": "uuid",
                    "applicationDate": "2025-01-10T10:00:00Z",
                    "status": "REVIEWED",
                    "user": {
                        "userId": "uuid",
                        "username": "john_doe",
                        "email": "john@example.com",
                        "profile": {
                            "fullName": "John Doe",
                            "phoneNumber": "+62812345678"
                        }
                    },
                    "job": {
                        "jobId": "uuid",
                        "title": "Senior Backend Developer",
                        "jobType": "FULLTIME",
                        "department": {
                            "departmentId": "uuid",
                            "departmentName": "Engineering"
                        },
                        "position": {
                            "positionId": "uuid",
                            "positionName": "Backend Developer"
                        }
                    }
                },
                "createdAt": "2025-01-15T10:00:00Z",
                "updatedAt": "2025-01-15T10:00:00Z"
            }
        }