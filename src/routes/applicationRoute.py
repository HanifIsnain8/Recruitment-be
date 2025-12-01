from fastapi import APIRouter, Depends, status, File, UploadFile, Form
from typing import Optional
from src.controllers.applicationController import applicationController
from src.schemas.applicationSchema import ApplicationCreate, ApplicationData, Application, ApplicationDataWithJob, RejectApplication
from src.middlewares.authMiddleware import admin_required, applicant_required
from src.schemas.responseSchema import SuccessResponse, ErrorResponse
from typing import List

router = APIRouter(prefix="/api/applications", tags=["Applications"])
@router.post(
    "",
    response_model=SuccessResponse[Application],
    status_code=status.HTTP_201_CREATED
)
async def create_Application(
    motivation: Optional[UploadFile] = File(None),
    cv: Optional[UploadFile] = File(None),
    portfolio: Optional[UploadFile] = File(None),
    userId: str = Form(...),
    jobId: str = Form(...),
    current_user=Depends(applicant_required)
):
    return await applicationController.createApplication(
        motivation,
        cv,
        portfolio,
        userId,
        jobId
    )

@router.get(
    "",
    response_model=SuccessResponse[List[ApplicationData]],
    status_code=status.HTTP_200_OK,
)
async def get_All_Applications(
        jobId: str | None = None,
        userId: str | None = None,
        current_user=Depends(admin_required)):
    return await applicationController.getAllApplications(jobId, userId)

@router.get(
        "/{application_id}",
        response_model=SuccessResponse[ApplicationDataWithJob],
        status_code=status.HTTP_200_OK)
async def get_Application_By_Id(application_id: str):
    return await applicationController.getApplicationById(application_id)

@router.get(
        "/job/{job_id}",
        response_model=SuccessResponse[List[ApplicationData]],
        status_code=status.HTTP_200_OK)
async def get_Applications_By_JobId(job_id: str):
    return await applicationController.getApplicationsByJobId(job_id)

@router.post(
    "/reject/{application_id}",
    response_model=SuccessResponse[ApplicationData],
    status_code=status.HTTP_200_OK
)
async def reject_application(application_id: str,data: RejectApplication ,current_user=Depends(admin_required)):
    return await applicationController.rejectApplication(application_id, data)