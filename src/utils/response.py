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
    return JSONResponse(
        status_code=status_code,
        content={
            "status": "error",
            "message": message,
        }
    )
