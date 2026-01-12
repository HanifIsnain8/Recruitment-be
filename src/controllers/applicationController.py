from fastapi import status
from src.utils.response import successResponse, errorResponse
from src.services.applicationService import applicationService
from src.services.jobService import jobService
from src.schemas.applicationSchema import Application, ApplicationData, Application, ApplicationDataWithJob, ApplicationCreate, RejectApplication
from src.utils.file import upload_file
from src.utils.email import send_application_rejection_email
from fastapi import UploadFile

class applicationController:
    async def createApplication(motivation: UploadFile | None, cv: UploadFile | None, portfolio: UploadFile | None, userId: str, jobId: str):
        try:
            job = await jobService.getJobById(jobId)
            if not job:
                return errorResponse(
                    message="Job not found",
                    status_code=status.HTTP_404_NOT_FOUND
                )
            print(job)
            if job["status"] != "Open":
                return errorResponse(
                    message="Cannot apply to a job that is not open",
                    status_code=status.HTTP_400_BAD_REQUEST
                )
            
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
                data=ApplicationData.model_validate(application),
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
        
    async def rejectApplication(application_id: str, reject_data: RejectApplication):
        try:
            app = await applicationService.getApplicationById(application_id)
            if not app:
                return errorResponse(
                    message="Application not found",
                    status_code=status.HTTP_404_NOT_FOUND
                )
            
            reject = await applicationService.rejectApplication(application_id, reject_data.reasonRejection) 

            send_rejection_email = await send_application_rejection_email(
                to_email=app.user.email,
                fullname=app.user.profile.fullName,
                job_title=app.job.title,
                reason_rejection=reject_data.reasonRejection
            )

            return successResponse(
                data=ApplicationData.model_validate(app),
                message="Application rejected successfully",
                status_code=status.HTTP_200_OK
            )
        except Exception as e:
            return errorResponse(str(e))