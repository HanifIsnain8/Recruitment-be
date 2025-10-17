from src.schemas.responseSchema import ResponseSchema
from src.schemas.jobSchema import JobCreate, JobUpdate, JobData
from src.services.jobService import jobService

class jobController:
    async def createJob(job: JobCreate):
        try:
            new_job = await jobService.createJob(job)
            return ResponseSchema(
                status="success",
                message="Job created successfully",
                data=new_job
            )
        except Exception as e:
            return ResponseSchema(
                status="error",
                message=str(e),
                data=None
            )

    async def getAllJobs():
        try:
            jobs = await jobService.getAllJobs()
            return ResponseSchema(
                status="success", 
                message="Jobs retrieved successfully", 
                data=jobs
            )
        except Exception as e:
            return ResponseSchema(
                status="error",
                message=str(e),
                data=None
            )

    async def getJobById(job_id):
        try:
            job = await jobService.getJobById(job_id)
            if not job:
                return ResponseSchema(
                    status="error",
                    message="Job not found",
                    data=None
                )
            else:
                return ResponseSchema(
                    status="success",
                    message="Job retrieved successfully",
                    data=job
                )
        except Exception as e:
            return ResponseSchema(
                status="error",
                message=str(e),
                data=None
            )

    async def updateJob(job_id, job: JobUpdate):
        try:
            updated_job = await jobService.updateJob(job_id, job)
            if not updated_job:
                return ResponseSchema(
                    status="error",
                    message="Job not found",
                    data=None
                )
            else:
                return ResponseSchema(
                    status="success",
                    message="Job updated successfully",
                    data=updated_job
                )
        except Exception as e:
            return ResponseSchema(
                status="error",
                message=str(e),
                data=None
            )


    async def deleteJob(job_id):
        try:
            deleted_job = await jobService.deleteJob(job_id)
            if deleted_job is None:
                return ResponseSchema(
                    status="error",
                    message="Job not found",
                    data=None
                )
            else:
                return ResponseSchema(
                    status="success",
                    message="Job deleted successfully",
                    data=deleted_job
                )
        except Exception as e:
            return ResponseSchema(
                status="error",
                message=str(e),
                data=None
            )