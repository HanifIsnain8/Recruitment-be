from fastapi import status
from src.utils.response import successResponse, errorResponse
from src.services.applicationService import applicationService
from src.schemas.applicationSchema import Application, ApplicationData, Application, ApplicationDataWithJob, ApplicationCreate
from src.utils.file import upload_file
from fastapi import UploadFile

class applicationController:
    async def createApplication(motivation: UploadFile | None, cv: UploadFile | None, portfolio: UploadFile | None, userId: str, jobId: str):
        try:
            motivation_url = await upload_file(motivation) if motivation else None
            cv_url = await upload_file(cv) if cv else None
            portfolio_url = await upload_file(portfolio) if portfolio else None

            application_data = ApplicationCreate(
                userId=userId,
                jobId=jobId,
                motivationUrl=motivation_url,
                cvUrl=cv_url,
                portfolioUrl=portfolio_url
            )

            new_application = await applicationService.createApplication(application_data)

            return successResponse(
                data=ApplicationData.model_validate(new_application),
                message="Application created successfully",
                status_code=status.HTTP_201_CREATED
            )
        except Exception as e:
            return errorResponse(str(e))
        
    async def getAllApplications(jobId: str | None, userId: str | None):
        try:
            filter = {}

            if jobId:
                filter["jobId"] = jobId

            if userId:
                filter["userId"] = userId

            applications = await applicationService.getAllApplications(filter)

            return successResponse(
                data=[ApplicationData.model_validate(app) for app in applications],
                message="Applications retrieved successfully",
                status_code=status.HTTP_200_OK
            )
        except Exception as e:
            return errorResponse(str(e))
        
    async def getApplicationById(application_id: str):
        try:
            application = await applicationService.getApplicationById(application_id)
            if not application:
                return errorResponse(
                    message="Application not found",
                    status_code=status.HTTP_404_NOT_FOUND
                )
            return successResponse(
                data=ApplicationDataWithJob.model_validate(application),
                message="Application retrieved successfully",
                status_code=status.HTTP_200_OK
            )
        except Exception as e:
            return errorResponse(str(e))
        
    async def getApplicationsByJobId(job_id: str):
        try:
            applications = await applicationService.getApplicationsByJobId(job_id)
            if not applications:
                return errorResponse(
                    message="No applications found for this job",
                    status_code=status.HTTP_404_NOT_FOUND
                )
            return successResponse(
                data=[ApplicationData.model_validate(app) for app in applications],
                message="Applications retrieved successfully",
                status_code=status.HTTP_200_OK
            )
        except Exception as e:
            return errorResponse(str(e))