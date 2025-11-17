from fastapi import status
from src.services.positionService import postionService
from src.utils.response import successResponse, errorResponse
from src.schemas.positionSchema import PositionData

class positionController:
    async def createPosition(position):
        try:
            newPosition = await postionService.createPosition(position)
            return successResponse(
                data=PositionData.model_validate(newPosition),
                message="Position created successfully",
                status_code=status.HTTP_201_CREATED
            )
        except Exception as e:
            return errorResponse(str(e))
        
    async def updatePosition(position_id, position):
        try:
            updatedPosition = await postionService.updatePosition(position_id, position)
            if not updatedPosition:
                return errorResponse(
                    message="Position not found",
                    status_code=status.HTTP_404_NOT_FOUND
                )
            return successResponse(
                data=PositionData.model_validate(updatedPosition),
                message="Position updated successfully",
                status_code=status.HTTP_200_OK
            )
        except Exception as e:
            return errorResponse(str(e))
