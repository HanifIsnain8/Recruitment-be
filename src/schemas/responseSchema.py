from typing import Generic, TypeVar, Optional
from pydantic import BaseModel, Field

T = TypeVar("T")

class SuccessResponse(BaseModel, Generic[T]):
    status: str = Field(..., example="success")
    message: str
    data: Optional[T] = None



class ErrorResponse(BaseModel):
    status: str = Field(..., example="error")
    message: str

