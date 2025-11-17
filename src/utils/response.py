from fastapi.responses import JSONResponse
from fastapi import status, HTTPException
from fastapi.encoders import jsonable_encoder
from src.schemas.responseSchema import SuccessResponse, ErrorResponse

def successResponse(message: str, data=None, status_code: int = status.HTTP_200_OK):
    encoded_data = jsonable_encoder(data)
    return JSONResponse(
        status_code=status_code,
        content=SuccessResponse(
            status="success",
            message=message,
            data=encoded_data
        ).dict(exclude_none=True)
    )


def errorResponse(message: str, status_code: int = status.HTTP_500_INTERNAL_SERVER_ERROR):
    return JSONResponse(
        status_code=status_code,
        content=ErrorResponse(
            status="error",
            message=message
        ).dict()
    )