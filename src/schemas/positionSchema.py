from typing import Optional, List
from datetime import datetime
from pydantic import BaseModel

class PositionBase(BaseModel):
    positionId: str
    positionName: str
    createdAt: datetime
    updatedAt: datetime

    class Config:
        from_attributes = True

class PositionCreate(BaseModel):
    positionName: str
    departmentId: str

class PositionUpdate(BaseModel):
    positionName: Optional[str] = None
    departmentId: Optional[str] = None

    class Config:
        from_attributes = True

class DepartmentDataLite(BaseModel):
    departmentId: str
    departmentName: str

    class Config:
        from_attributes = True

class PositionData(PositionBase):
    department: DepartmentDataLite

    class Config:
        from_attributes = True



