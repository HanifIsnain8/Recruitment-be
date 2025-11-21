from fastapi import APIRouter, Depends, status
from src.controllers.positionController import positionController
from src.schemas.positionSchema import PositionCreate, PositionData
from src.middlewares.authMiddleware import admin_required
from src.schemas.responseSchema import SuccessResponse, ErrorResponse

router = APIRouter(prefix="/api/positions", tags=["Positions"])

@router.post(
        "",
        response_model=SuccessResponse[PositionData],
        status_code=status.HTTP_201_CREATED)
async def create_Position(position: PositionCreate, current_user=Depends(admin_required)):
    return await positionController.createPosition(position)
@router.put(
        "/{position_id}",
        response_model=SuccessResponse[PositionData],
        status_code=status.HTTP_200_OK)
async def update_Position(position_id: str, position: PositionCreate):
    return await positionController.updatePosition(position_id, position)
