from src.services.userService import userService
from src.utils.response import successResponse, errorResponse
from fastapi import status
from src.schemas.userSchema import UserData

class userController:
    async def getAllUsers():
        try:
            users = await userService.getAllApplicants()
            if not users:
                return errorResponse(
                    message="No users found",
                    status_code=status.HTTP_404_NOT_FOUND)
            return successResponse(
                message="Users retrieved successfully",
                data=[UserData.model_validate(user) for user in users],
                status_code=status.HTTP_200_OK)
        except Exception as e:
            return errorResponse(str(e))
        
    async def getUserbyId(user_id: str):
        try:
            user = await userService.getUserbyId(user_id)
            if not user:
                return errorResponse(
                    message="User not found",
                    status_code=status.HTTP_404_NOT_FOUND)
            return successResponse(
                message="User retrieved successfully",
                data=UserData.model_validate(user),
                status_code=status.HTTP_200_OK)
        except Exception as e:
            return errorResponse(str(e))
        
    async def updateUserbyId(user_id: str, data):
        try:
            updated_user = await userService.updateUserbyId(user_id, data.model_dump(exclude_unset=True))
            if not updated_user:
                return errorResponse(
                    message="User not found",
                    status_code=status.HTTP_404_NOT_FOUND)
            return successResponse(
                message="User updated successfully",
                data=UserData.model_validate(updated_user),
                status_code=status.HTTP_200_OK)
        except Exception as e:
            return errorResponse(str(e))