from src.schemas.jobSchema import JobCreate, JobUpdate, JobData, JobAppliedData
from src.services.jobService import jobService
from src.utils.response import successResponse, errorResponse
from fastapi import status

class jobController:
    
    async def createJob(job: JobCreate):
        try:
            new_job = await jobService.createJob(job)
            return successResponse(
                message="Job created successfully",
                data =JobData.model_validate(new_job),
                status_code=status.HTTP_201_CREATED)
        except Exception as e:
            return errorResponse(str(e))

    async def getAllJobs(departmentId: str = None, positionId: str = None):
        try:
            filter = {
                "departmentId": departmentId,
                "positionId": positionId
            }
            filter = {k: v for k, v in filter.items() if v is not None}
            jobs = await jobService.getAllJobs(filter)
            if not jobs:
                return errorResponse(
                    message="No jobs found",
                    status_code=status.HTTP_404_NOT_FOUND)
            return successResponse(
                message="Jobs retrieved successfully",
                data=[JobData.model_validate(job) for job in jobs],
                status_code=status.HTTP_200_OK)
        except Exception as e:
            return errorResponse(str(e))

    async def getAllJobsWithApplications(userId: str):
        try:
            jobs = await jobService.getAllJobsWithApplications(userId)
            if not jobs:
                return errorResponse(
                    message="No jobs found",
                    status_code=status.HTTP_404_NOT_FOUND)
            return successResponse(
                message="Jobs with applications retrieved successfully",
                data=[JobAppliedData.model_validate(job) for job in jobs],
                status_code=status.HTTP_200_OK)
        except Exception as e:
            return errorResponse(str(e))

    async def getJobById(job_id: str):
        try:
            job = await jobService.getJobById(job_id)
            if not job:
                return errorResponse(
                    message="Job not found",
                    status_code=status.HTTP_404_NOT_FOUND)
            return successResponse(
                message="Job retrieved successfully",
                data=JobData.model_validate(job),
                status_code=status.HTTP_200_OK)
        except Exception as e:
            return errorResponse(str(e))

    async def updateJob(job_id: str, job: JobUpdate):
        try:
            updated_job = await jobService.updateJob(job_id, job)
            if not updated_job:
                return errorResponse(
                    message="Job not found",
                    status_code=status.HTTP_404_NOT_FOUND)
            return successResponse(
                message="Job updated successfully",
                data=JobData.model_validate(updated_job),
                status_code=status.HTTP_200_OK)
        except Exception as e:
            return errorResponse(str(e))

    async def deleteJob(job_id: str):
        try:
            deleted_job = await jobService.deleteJob(job_id)
            if not deleted_job:
                return errorResponse(
                    message="Job not found",
                    status_code=status.HTTP_404_NOT_FOUND)
            return successResponse(
                message="Job deleted successfully",
                status_code=status.HTTP_200_OK)
        except Exception as e:
            return errorResponse(str(e))
        
    async def getJobsUserApplied(user_id: str):
        try:
            jobs = await jobService.getJobsUserApplied(user_id)
            if not jobs:
                return errorResponse(
                    message="No applied jobs found for the user",
                    status_code=status.HTTP_404_NOT_FOUND)
            return successResponse(
                message="Applied jobs retrieved successfully",
                data=[JobAppliedData.model_validate(job) for job in jobs],
                status_code=status.HTTP_200_OK)
        except Exception as e:
            return errorResponse(str(e))