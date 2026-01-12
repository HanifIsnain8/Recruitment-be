from pydantic import BaseModel, ConfigDict
from enum import Enum
from datetime import datetime
from typing import Optional, List
from src.schemas.applicationSchema import ApplicationData
from src.schemas.userSchema import UserWithProfile

# Enums
class JobType(str, Enum):
    FULLTIME = "FULLTIME"
    CONTRACT = "CONTRACT"
    INTERN = "INTERN"

class SalaryType(str, Enum):
    NEGOTIABLE = "NEGOTIABLE"
    FIXED = "FIXED"

class ExperienceLevel(str, Enum):
    FRESHGRADUATE = "FRESHGRADUATE"
    LESS_THAN_1_YEAR = "LESS_THAN_1_YEAR"
    ONE_TO_THREE_YEARS = "ONE_TO_THREE_YEARS"
    MORE_THAN_3_YEARS = "MORE_THAN_3_YEARS"

# Base config
class ORMBase(BaseModel):
    model_config = ConfigDict(from_attributes=True)

# Department & Position
class DepartmentBase(ORMBase):
    departmentId: str
    departmentName: str

class PositionBase(ORMBase):
    positionId: str
    positionName: str

# Job Models
class JobBase(BaseModel):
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
    totalApplicants: int
    status: str

class JobCreate(BaseModel):
    title: str
    description: str
    responsibilities: str
    benefits: str
    startDate: Optional[datetime] = datetime.utcnow()
    endDate: datetime 
    jobType: JobType
    salaryType: SalaryType
    experienceLevel: ExperienceLevel
    skills: List[str] = []
    benefitsList: List[str] = []
    departmentId: str
    positionId: str

class JobUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    responsibilities: Optional[str] = None
    benefits: Optional[str] = None
    startDate: Optional[datetime] = None
    endDate: Optional[datetime] = None
    jobType: Optional[JobType] = None
    salaryType: Optional[SalaryType] = None
    experienceLevel: Optional[ExperienceLevel] = None
    skills: Optional[List[str]] = None
    benefitsList: Optional[List[str]] = None
    departmentId: Optional[str] = None
    positionId: Optional[str] = None

class JobData(JobBase, ORMBase):
    jobId: str
    createdAt: datetime
    updatedAt: datetime
    department: DepartmentBase
    position: PositionBase

# Application Models (simplified)
class ApplicationDataSimple(ORMBase):
    applicationId: str
    applicationDate: datetime
    status: str
    motivationUrl: Optional[str] = None
    cvUrl: Optional[str] = None
    portfolioUrl: Optional[str] = None

# Job with Applications
class JobAppliedData(JobBase, ORMBase):
    jobId: str
    department: DepartmentBase
    position: PositionBase
    applications: Optional[List[ApplicationDataSimple]] = None