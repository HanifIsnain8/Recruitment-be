from fastapi import status
from src.utils.response import successResponse, errorResponse
from src.services.offerService import offerService
from src.services.applicationService import applicationService
from src.services.userService import userService
from src.schemas.offerSchema import OfferCreate, OfferData, OfferDataDetail
from src.utils.email import send_offer_email
from datetime import datetime, timezone

class offerController:

    async def createOffer(data: OfferCreate):
        try:
            app = await applicationService.getApplicationById(data.applicationId)
            if not app:
                return errorResponse(
                    message="Application not found",
                    status_code=404
            )

            if exitsting_offer := await offerService.getOfferbyApplicationId(data.applicationId):
                return errorResponse(
                    message="Offer already exists for this application",
                    status_code=400
                )

            if app.status != "INTERVIEW":
                return errorResponse(
                    message="Offer can only be created for applications in INTERVIEW stage",
                    status_code=400
                )

            
            created = await offerService.createOffer(data)
            
            await applicationService.updateApplicationStatus(data.applicationId,"OFFERED")

            email_sent = await send_offer_email(
                to_email=app.user.email,
                fullname=app.user.profile.fullName,
                job_title=app.job.title,
                department=app.job.department.departmentName,
                position=app.job.position.positionName,
                status_work=app.job.jobType,
                start_date=created.startDate,
                salary=created.salaryAmount,
                confirm_deadline=created.confirmDeadline
            )

            if not email_sent:
                return errorResponse(
                    message="Failed to send offer email",
                    status_code=status.HTTP_500_INTERNAL_SERVER_ERROR
                )

            return successResponse(
                data=OfferData.model_validate(created),
                message="Offer created successfully",
                status_code=status.HTTP_201_CREATED
            )

        except Exception as e:
            return errorResponse(str(e))
        
    async def getAllOfferbyUserId(userId: str):
        try:
            offer = await offerService.getOfferbyuserId(userId)
            if not offer:
                return errorResponse(
                    message="No offers found for this user",
                    status_code=status.HTTP_404_NOT_FOUND
                )
                
            return successResponse(
                data=[OfferDataDetail.model_validate(off) for off in offer],
                message="Offers retrieved successfully",
                status_code=status.HTTP_200_OK
            )
        except Exception as e:
            return errorResponse(
                message=str(e),
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR
            )    
        
    async def getOfferbyJobId(jobId: str):
        try:
            offer = await offerService.getOfferbyJobId(jobId)
            if not offer:
                return errorResponse(
                    message="No offers found for this job",
                    status_code=status.HTTP_404_NOT_FOUND
                )
            
            return successResponse(
                data=[OfferDataDetail.model_validate(off) for off in offer],
                message="Offers retrieved successfully",
                status_code=status.HTTP_200_OK
            )
        except Exception as e:
            return errorResponse(
                message=str(e),
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
        
    async def rejectOffer(offerId: str,userId: str):
        try:
            offer = await offerService.getOfferbyId(offerId)
            if not offer:
                return errorResponse(
                    message="Offer not found",
                    status_code=status.HTTP_404_NOT_FOUND
                )
            
            today = datetime.now(timezone.utc).date()
            deadline = offer.confirmDeadline.date()
            if offer.status == "PENDING" and today > deadline:
                await offerService.markExpired(offerId)
                return errorResponse(
                    message="Offer has expired",
                    status_code=status.HTTP_410_GONE
                )
            
            if offer.status != "PENDING":
                return errorResponse(
                    message="Offer has already been responded",
                    status_code=status.HTTP_400_BAD_REQUEST
                )
            
            app = await applicationService.getApplicationById(offer.applicationId)
            if app.userId != userId:
                return errorResponse(
                    message="You are not authorized to reject this offer",
                    status_code=status.HTTP_403_FORBIDDEN
                )
            
            offer = await offerService.rejectOffer(offerId)
            app = await applicationService.updateApplicationStatus(offer.applicationId, "REJECTED")
            return successResponse(
                data=OfferData.model_validate(offer),
                message="Offer rejected successfully",
                status_code=status.HTTP_200_OK
            )
        except Exception as e:
            return errorResponse(str(e))

    async def acceptOffer(offerId: str,userId: str):
        try:
            offer = await offerService.getOfferbyId(offerId)
            if not offer:
                return errorResponse(
                    message="Offer not found",
                    status_code=status.HTTP_404_NOT_FOUND
                )
            
            today = datetime.now(timezone.utc).date()
            deadline = offer.confirmDeadline.date()
            if offer.status == "PENDING" and today > deadline:
                await offerService.markExpired(offerId)
                return errorResponse(
                    message="Offer has expired",
                    status_code=status.HTTP_410_GONE
                )
            
            if offer.status != "PENDING":
                return errorResponse(
                    message="Offer has already been responded",
                    status_code=status.HTTP_400_BAD_REQUEST
                )
            
            app = await applicationService.getApplicationById(offer.applicationId)
            if app.userId != userId:
                return errorResponse(
                    message="You are not authorized to accept this offer",
                    status_code=status.HTTP_403_FORBIDDEN
                )
            offer = await offerService.acceptOffer(offerId)
            await applicationService.updateApplicationStatus(offer.applicationId, "ACCEPTED")
            new_employee = await userService.changeToEmployee(app,offer)
            return successResponse(
                data=OfferData.model_validate(offer),
                message="Offer accepted successfully",
                status_code=status.HTTP_200_OK
            )
        except Exception as e:
            return errorResponse(str(e))
        
    async def getOfferbyUserId(userId: str):
        try:
            offer = await offerService.getOfferbyuserId(userId)
            if not offer:
                return errorResponse(
                    message="No offers found for this user",
                    status_code=status.HTTP_404_NOT_FOUND
                )
            
            return successResponse(
                data=[OfferData.model_validate(off) for off in offer],
                message="Offers retrieved successfully",
                status_code=status.HTTP_200_OK
            )
        except Exception as e:
            return errorResponse(
                message=str(e),
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR
            )