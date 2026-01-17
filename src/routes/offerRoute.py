from fastapi import APIRouter, Depends, status, File, UploadFile, Form
from typing import Optional
from src.controllers.offerController import offerController
from src.schemas.offerSchema import OfferCreate, OfferData
from src.middlewares.authMiddleware import requireAdmin, requireApplicant, getCurrentUser
from src.schemas.responseSchema import SuccessResponse, ErrorResponse

router = APIRouter(prefix="/api/offers", tags=["Offers"])

@router.post(
        "", 
        response_model=SuccessResponse[OfferData],
        status_code=status.HTTP_201_CREATED)
async def create_Offer(offer: OfferCreate, current_user=Depends(requireAdmin)):
    return await offerController.createOffer(offer)

@router.post("/{offerId}/reject", response_model=SuccessResponse[OfferData], status_code=status.HTTP_200_OK)
async def reject_Offer(offerId: str, current_user=Depends(requireApplicant)):
    return await offerController.rejectOffer(offerId, current_user.userId)

@router.post("/{offerId}/accept", response_model=SuccessResponse[OfferData], status_code=status.HTTP_200_OK)
async def accept_Offer(offerId: str, current_user=Depends(requireApplicant)):
    return await offerController.acceptOffer(offerId, current_user.userId)

@router.get("/me",response_model= SuccessResponse[list[OfferData]], status_code=status.HTTP_200_OK)
async def get_All_Offer_by_UserId( current_user=Depends(getCurrentUser)):
    return await offerController.getAllOfferbyUserId(current_user.userId)

@router.get("",response_model= SuccessResponse[list[OfferData]], status_code=status.HTTP_200_OK)
async def get_All_Offer(
        jobId: str | None = None,
        userId: str | None = None,
        current_user=Depends(requireAdmin)):
    return await offerController.getAlloffer(user_id=userId, job_id=jobId)