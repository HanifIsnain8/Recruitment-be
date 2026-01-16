from pydantic import BaseModel, Field, UUID4
from datetime import datetime, date
from typing import Optional
from enum import Enum

from src.schemas.interviewSchema import ApplicationSimple

class OfferStatus(str, Enum):
    PENDING = "PENDING"
    EXPIRED = "EXPIRED"
    ACCEPTED = "ACCEPTED"
    REJECTED = "REJECTED"

class OfferBase(BaseModel):
    salaryAmount: int
    startDate: date
    confirmDeadline: date
    status: OfferStatus


class OfferCreate(BaseModel):
    applicationId: str
    salaryAmount: int
    startDate: date
    confirmDeadline: date

class OfferData(BaseModel):
    offerId: str
    applicationId: str
    status: OfferStatus
    salaryAmount: int
    startDate: date
    confirmDeadline: date
    responseDate: Optional[datetime] = None
    createdAt: datetime
    updatedAt: datetime

    class Config:
        from_attributes = True


class OfferDataDetail(OfferData):
    application: Optional[ApplicationSimple] = None

    class Config:
        from_attributes = True