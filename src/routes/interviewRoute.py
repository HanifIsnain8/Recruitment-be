from fastapi import APIRouter, status, Depends
from src.controllers.interviewController import interviewController
from src.schemas.interviewSchema import InterviewCreate, InterviewData, InterviewDetailData, InterviewReview
from src.middlewares.authMiddleware import requireAdmin, requireApplicant

router = APIRouter(prefix="/api/interviews", tags=["Interviews"])

@router.post(
    "",
    response_model=InterviewData,
    status_code=status.HTTP_201_CREATED,
    dependencies=[Depends(requireAdmin)],
)
async def create_interview(interview: InterviewCreate):
    return await interviewController.createInterview(interview)

@router.get(
    "/me",
    response_model=list[InterviewDetailData],
    status_code=status.HTTP_200_OK,
)
async def get_my_interviews(current_user=Depends(requireApplicant)):
    return await interviewController.getInterviewsByUserId(current_user.userId)

@router.put(
    "/{interview_id}",
    response_model=InterviewData,
    status_code=status.HTTP_200_OK,
    dependencies=[Depends(requireAdmin)],
)
async def update_interview(interview_id: str, interview: InterviewCreate):
    return await interviewController.updateInterview(interview_id, interview)

@router.put(
    "/{interview_id}/review",
    response_model=InterviewReview,
    status_code=status.HTTP_200_OK,
    dependencies=[Depends(requireAdmin)],
)
async def review_interview(interview_id: str, review: InterviewReview):
    return await interviewController.reviewInterview(interview_id, review)

@router.post(
    "/{interview_id}/complete",
    response_model=InterviewData,
    status_code=status.HTTP_200_OK,
    dependencies=[Depends(requireAdmin)],
)
async def complete_interview(interview_id: str):
    return await interviewController.completeInterview(interview_id)

@router.get(
    "/job/{job_id}",
    response_model=list[InterviewDetailData],
    status_code=status.HTTP_200_OK,
    dependencies=[Depends(requireAdmin)],
)
async def get_interviews_by_job_id(job_id: str):
    return await interviewController.getInterviewsByJobId(job_id)

@router.get(
    "",
    response_model=list[InterviewDetailData],
    status_code=status.HTTP_200_OK,
    dependencies=[Depends(requireAdmin)],
)
async def get_all_interviews():
    return await interviewController.getAllInterviews()