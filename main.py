from fastapi import FastAPI
from src.config.database import db
from src.routes import authRoute, jobRoute

app = FastAPI()

@app.on_event("startup")
async def startup():
    await db.connect()

@app.on_event("shutdown")
async def shutdown():
    await db.disconnect()

@app.get("/")
def read_root():
    return {"message": "it works!"}

app.include_router(authRoute.router)
app.include_router(jobRoute.router)