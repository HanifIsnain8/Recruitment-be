from fastapi import HTTPException
from fastapi.responses import JSONResponse

def SuccessResponse(message: str = "Success", status_code: int = 200):
    return JSONResponse(
        status_code=status_code,
        content={
            "status": "success",
            "message": message,
        }
    )

def ErrorResponse(message: str, status_code: int = 400):
    raise HTTPException(
        status_code=status_code,
        detail={
            "status": "error",
            "message": message
        }
    )
