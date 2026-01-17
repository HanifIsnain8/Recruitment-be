from fastapi import APIRouter, Query, Depends, status
from src.schemas.responseSchema import SuccessResponse, ErrorResponse
from src.schemas.jobSchema import JobCreate, JobUpdate, JobData,JobAppliedData
from src.controllers.jobController import jobController
from typing import List
from src.middlewares.authMiddleware import requireAdmin, getCurrentUser

router = APIRouter(prefix="/api/jobs", tags=["Jobs"])

@router.post(
    "",
    response_model=SuccessResponse[JobData],
    status_code=status.HTTP_201_CREATED,
    responses={
        201: {"model": SuccessResponse[JobData], "description": "Job created successfully"},
        400: {"model": ErrorResponse, "description": "Bad Request"},
        500: {"model": ErrorResponse, "description": "Internal Server Error"},
    },
)
async def create_job(job: JobCreate, current_user=Depends(requireAdmin)):
    return await jobController.createJob(job)

@router.get(
    "",
    response_model=SuccessResponse[list[JobData]],
    status_code=status.HTTP_200_OK,
    responses={
        200: {"model": SuccessResponse[list[JobData]], "description": "Jobs retrieved successfully"},
        404: {"model": ErrorResponse, "description": "No jobs found"},
        500: {"model": ErrorResponse, "description": "Internal Server Error"},
    },
)
async def get_all_jobs(
    departmentId: str | None = Query(None, description="Filter jobs by department ID"),
    positionId: str | None = Query(None, description="Filter jobs by position ID")
):
    return await jobController.getAllJobs(departmentId, positionId)

@router.get(
    "/applied",
    response_model=SuccessResponse[list[JobAppliedData]],
    status_code=status.HTTP_200_OK,
    responses={
        200: {"model": SuccessResponse[list[JobAppliedData]], "description": "Applied jobs retrieved successfully"},
        404: {"model": ErrorResponse, "description": "No applied jobs found"},
        500: {"model": ErrorResponse, "description": "Internal Server Error"},
    },
)
async def get_all_jobs_with_applications(current_user=Depends(getCurrentUser)):
    return await jobController.getAllJobsWithApplications(current_user.userId)

@router.get(
    "/applied/me",
    response_model=SuccessResponse[list[JobAppliedData]],
    status_code=status.HTTP_200_OK,
    responses={
        200: {"model": SuccessResponse[list[JobAppliedData]], "description": "Applied jobs retrieved successfully"},
        404: {"model": ErrorResponse, "description": "No applied jobs found"},
        500: {"model": ErrorResponse, "description": "Internal Server Error"},
    },
)
async def get_jobs_user_applied(current_user=Depends(getCurrentUser)):
    return await jobController.getJobsUserApplied(current_user.userId)

@router.get(
    "/{job_id}",
    response_model=SuccessResponse[JobData],
    status_code=status.HTTP_200_OK,
    responses={
        200: {"model": SuccessResponse[JobData], "description": "Job retrieved successfully"},
        404: {"model": ErrorResponse, "description": "Job not found"},
        500: {"model": ErrorResponse, "description": "Internal Server Error"},
    },
)
async def get_job_by_id(job_id: str):
    return await jobController.getJobById(job_id)

@router.put(
    "/{job_id}",
    response_model=SuccessResponse[JobData],
    status_code=status.HTTP_200_OK,
    responses={
        200: {"model": SuccessResponse[JobData], "description": "Job updated successfully"},
        404: {"model": ErrorResponse, "description": "Job not found"},
        500: {"model": ErrorResponse, "description": "Internal Server Error"},
    },
)
async def update_job(job_id: str, job: JobUpdate, current_user=Depends(requireAdmin)):
    return await jobController.updateJob(job_id, job)

@router.delete(
    "/{job_id}",
    response_model=SuccessResponse[JobData],
    status_code=status.HTTP_200_OK,
    responses={
        200: {"model": SuccessResponse[JobData], "description": "Job deleted successfully"},
        404: {"model": ErrorResponse, "description": "Job not found"},
        500: {"model": ErrorResponse, "description": "Internal Server Error"},
    },
)
async def delete_job(job_id: str, current_user=Depends(requireAdmin)):
    return await jobController.deleteJob(job_id)
