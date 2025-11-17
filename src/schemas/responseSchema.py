from pydantic import BaseModel, Field
from typing import Generic, TypeVar, Optional, List

T = TypeVar("T")

class SuccessResponse(BaseModel, Generic[T]):
    status: str = Field(..., example="success")
    message: str
    data: Optional[T] = None



class ErrorResponse(BaseModel):
    status: str = Field(..., example="error")
    message: str

class PaginationMeta(BaseModel):
    """Pagination metadata"""
    page: int = Field(..., description="Current page number")
    limit: int = Field(..., description="Items per page")
    total: int = Field(..., description="Total number of items")
    totalPages: int = Field(..., description="Total number of pages")

class PaginatedResponse(BaseModel, Generic[T]):
    """Standard paginated response format"""
    success: bool = True
    message: str
    data: List[T]
    meta: PaginationMeta