from fastapi import APIRouter, Depends
from src.controllers.StatsController import StatsController
from src.middlewares.authMiddleware import requireAdmin
from src.schemas.responseSchema import SuccessResponse
from fastapi import status

router = APIRouter(
    prefix="/api/stats",
    tags=["Stats"]
)

@router.get(
    "",
    response_model=SuccessResponse[dict]
)
async def get_admin_stats(
):
    return await StatsController.getStats()
