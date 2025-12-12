from fastapi import APIRouter, status, Depends
from src.controllers.interviewController import interviewController
from src.schemas.interviewSchema import InterviewCreate, InterviewData, InterviewDetailData
from src.middlewares.authMiddleware import admin_required, applicant_required

router = APIRouter(prefix="/api/interviews", tags=["Interviews"])

@router.post(
    "",
    response_model=InterviewData,
    status_code=status.HTTP_201_CREATED,
    dependencies=[Depends(admin_required)],
)
async def create_interview(interview: InterviewCreate):
    return await interviewController.createInterview(interview)

@router.get(
    "/me",
    response_model=list[InterviewDetailData],
    status_code=status.HTTP_200_OK,
)
async def get_my_interviews(current_user=Depends(applicant_required)):
    return await interviewController.getInterviewsByUserId(current_user.userId)

@router.put(
    "/{interview_id}",
    response_model=InterviewData,
    status_code=status.HTTP_200_OK,
    dependencies=[Depends(admin_required)],
)
async def update_interview(interview_id: str, interview: InterviewCreate):
    return await interviewController.updateInterview(interview_id, interview)

@router.get(
    "",
    response_model=list[InterviewDetailData],
    status_code=status.HTTP_200_OK,
    dependencies=[Depends(admin_required)],
)
async def get_all_interviews():
    return await interviewController.getAllInterviews()