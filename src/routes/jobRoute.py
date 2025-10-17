from fastapi import APIRouter
from src.schemas.responseSchema import ResponseSchema
from src.schemas.jobSchema import JobCreate, JobUpdate, JobData
from src.controllers.jobController import jobController
from fastapi import status

router = APIRouter(prefix="/api/jobs", tags=["Jobs"])

@router.post("", response_model=ResponseSchema[JobData], status_code=status.HTTP_201_CREATED)
async def create_job(job: JobCreate):
    return await jobController.createJob(job)
@router.get("", response_model=ResponseSchema[list[JobData]], status_code=status.HTTP_200_OK)
async def get_all_jobs():
    return await jobController.getAllJobs()
@router.get("/{job_id}", response_model=ResponseSchema[JobData], status_code=status.HTTP_200_OK)
async def get_job_by_id(job_id: str):
    return await jobController.getJobById(job_id)
@router.put("/{job_id}", response_model=ResponseSchema[JobData], status_code=status.HTTP_200_OK)
async def update_job(job_id: str, job: JobUpdate):
    return await jobController.updateJob(job_id, job)
@router.delete("/{job_id}", response_model=ResponseSchema[JobData], status_code=status.HTTP_200_OK)
async def delete_job(job_id: str):
    return await jobController.deleteJob(job_id)