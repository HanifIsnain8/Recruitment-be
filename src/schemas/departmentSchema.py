from typing import Optional, List
from datetime import datetime
from pydantic import BaseModel

class DepartmentBase(BaseModel):
    departmentId: str
    departmentName: str
    createdAt: datetime
    updatedAt: datetime

    class Config:
        from_attributes = True

class DepartmentCreate(BaseModel):
    departmentName: str

class DepartmentUpdate(BaseModel):
    departmentName: Optional[str] = None

    class Config:
        from_attributes = True

class PositionDataLite(BaseModel):
    positionId: str
    positionName: str

    class Config:
        from_attributes = True

class DepartmentData(DepartmentBase):
    positions: Optional[List[PositionDataLite]] = None

    class Config:
        from_attributes = True