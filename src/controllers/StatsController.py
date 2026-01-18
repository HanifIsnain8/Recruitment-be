from src.services.StatsService import StatsService
from src.utils.response import successResponse

class StatsController:
    
    async def getStats():
        stats = await StatsService.get_admin_stats()
        application_status = await StatsService.get_application_status_stats()

        data = {
            "stats": stats,
            "applicationStatus": application_status
        }

        return successResponse(
            message="Stats fetched successfully",
            data=data
        )

