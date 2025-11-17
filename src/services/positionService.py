from src.config.database import db
from src.schemas.positionSchema import PositionCreate, PositionUpdate

class postionService:
    async def createPosition(position: PositionCreate):
        newPosition = await db.position.create(
            data=position.model_dump(),
            include={
                "department": True
            }
        )
        return newPosition
    
    async def updatePosition(position_id, position):
        updatedPosition = await db.position.update(
            where={
                "positionId": position_id
            },
            data=position.model_dump(),
            include={
                "department": True
            }
        )
        if not updatedPosition:
            return None
        return updatedPosition