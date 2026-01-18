from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from src.config.database import db
from src.routes import authRoute, jobRoute, userRoute, departmentRoute, positionRoute, applicationRoute, interviewRoute, offerRoute, StatsRoute
from fastapi.exceptions import HTTPException
from src.schemas.responseSchema import ErrorResponse
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles
import os

app = FastAPI()

uploads_dir = os.path.join(os.getcwd(), "uploads")
os.makedirs(uploads_dir, exist_ok=True)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.mount("/uploads", StaticFiles(directory=uploads_dir), name="uploads")

@app.on_event("startup")
async def startup():
    await db.connect()

@app.on_event("shutdown")
async def shutdown():
    await db.disconnect()

@app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException):
    return JSONResponse(
        status_code=exc.status_code,
        content=ErrorResponse(
            status="error",
            message=exc.detail
        ).dict()
    )


@app.get("/")
def read_root():
    return {"message": "it works!"}

app.include_router(authRoute.router)
app.include_router(userRoute.router)
app.include_router(departmentRoute.router)
app.include_router(positionRoute.router)
app.include_router(jobRoute.router)
app.include_router(applicationRoute.router)
app.include_router(interviewRoute.router)
app.include_router(offerRoute.router)
app.include_router(StatsRoute.router)