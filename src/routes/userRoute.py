from fastapi import APIRouter, Depends, status
from src.controllers.userController import userController
from src.schemas.responseSchema import SuccessResponse, ErrorResponse
from src.schemas.userSchema import UserData, UserUpdate
from src.middlewares.authMiddleware import getCurrentUser, requireAdmin

router = APIRouter(prefix="/api/users", tags=["Users"])

@router.get(
    "",
    response_model=SuccessResponse[list[UserData]])
async def get_all_users(current_user=Depends(requireAdmin)):
    return await userController.getAllUsers()

@router.get(
        "/{user_id}",
        response_model=SuccessResponse[UserData])
async def get_user_by_id(user_id: str, current_user=Depends(getCurrentUser)):
    return await userController.getUserbyId(user_id)

@router.put(
        "/{user_id}",
        response_model=SuccessResponse[UserData])
async def update_user_by_id(user_id: str, data: UserUpdate, current_user=Depends(getCurrentUser)):
    return await userController.updateUserbyId(user_id, data)