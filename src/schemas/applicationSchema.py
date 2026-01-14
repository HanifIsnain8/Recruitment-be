from typing import Optional, List
from datetime import datetime
from pydantic import BaseModel, ConfigDict, field_serializer
from enum import Enum
from src.config.setting import settings

BASE_URL = "https://ln02mb2v-8000.asse.devtunnels.ms"

# Enums
class ApplicationStatus(str, Enum):
    APPLIED = "APPLIED"
    INTERVIEW = "INTERVIEW"
    OFFERED = "OFFERED"
    REJECTED = "REJECTED"
    ACCEPTED = "ACCEPTED"

class JobType(str, Enum):
    FULLTIME = "FULLTIME"
    CONTRACT = "CONTRACT"
    INTERN = "INTERN"

class SalaryType(str, Enum):
    NEGOTIABLE = "NEGOTIABLE"
    FIXED = "FIXED"

class ExperienceLevel(str, Enum):
    FRESGRADUATE = "FRESGRADUATE"
    LESS_THAN_1_YEAR = "LESS_THAN_1_YEAR"
    ONE_TO_THREE_YEARS = "ONE_TO_THREE_YEARS"
    MORE_THAN_3_YEARS = "MORE_THAN_3_YEARS"

class ORMBase(BaseModel):
    model_config = ConfigDict(from_attributes=True)

class DepartmentBase(ORMBase):
    departmentId: str
    departmentName: str

class PositionBase(ORMBase):
    positionId: str
    positionName: str

class ProfileLite(ORMBase):
    profileId: str
    fullName: Optional[str] = None

class UserLite(ORMBase):
    userId: str
    username: str
    email: str
    profile: Optional[ProfileLite] = None

class JobData(ORMBase):
    jobId: str
    title: str
    description: str
    responsibilities: str
    benefits: str
    startDate: datetime
    endDate: datetime
    jobType: JobType
    salaryType: SalaryType
    experienceLevel: ExperienceLevel
    skills: List[str] = []
    benefitsList: List[str] = []
    createdAt: datetime
    updatedAt: datetime
    department: DepartmentBase
    position: PositionBase

class ApplicationBase(ORMBase):
    motivationUrl: Optional[str] = None
    cvUrl: Optional[str] = None
    portfolioUrl: Optional[str] = None


class ApplicationCreate(BaseModel):
    userId: str
    jobId: str
    motivationUrl: Optional[str] = None
    cvUrl: Optional[str] = None
    portfolioUrl: Optional[str] = None

class ApplicationUpdate(ApplicationBase):
    pass

class Application(BaseModel):
    applicationId: str
    applicationDate: str
    status: str
    createdAt: str
    updatedAt: str
    jobId: str
    motivationUrl: str | None = None
    cvUrl: str | None = None
    portfolioUrl: str | None = None

class ApplicationData(ApplicationBase):
    applicationId: str
    applicationDate: datetime
    status: ApplicationStatus
    createdAt: datetime
    updatedAt: datetime
    jobId: str
    user: Optional[UserLite] = None

    model_config = ConfigDict(from_attributes=True)

    @field_serializer("motivationUrl", "cvUrl", "portfolioUrl", mode="plain")
    def add_base_url(self, v):
        if v and not v.startswith("http"):
            return f"{BASE_URL}/{v.lstrip('/')}"
        return v

class ApplicationDataWithJob(ApplicationData):
    job: Optional[JobData] = None

class RejectApplication(BaseModel):
    reasonRejection: str