from src.config.database import db
from src.schemas.jobSchema import JobCreate, JobUpdate, JobData
from typing import List, Optional
from datetime import datetime

class jobService:
    async def createJob(job: JobCreate):
        newJob = await db.job.create(
            data=job.model_dump(),
            include={
                "department": True,
                "position": True
            }
        )
        return JobData.model_validate(newJob)

    async def getAllJobs(filter: dict):
        where_clause = {"deletedAt": None}
        where_clause.update(filter)
        jobsList = await db.job.find_many(
            where=where_clause,
            include={
                "department": True,
                "position": True
            }
        )
        if not jobsList:
            return None
        return [JobData.model_validate(job) for job in jobsList]

    async def getJobById(job_id: str):
        job = await db.job.find_first(
            where={
                "jobId": job_id,
                "deletedAt": None
            },
            include={
                "department": True,
                "position": True
            }
        )
        if not job:
            return None
        return JobData.model_validate(job)

    async def updateJob(job_id: str, job: JobUpdate):
        updatedJob = await db.job.update(
            where={
                "jobId": job_id
            },
            data=job.model_dump(),
            include={
                "department": True,
                "position": True
            }
        )
        if not updatedJob:
            return None
        return JobData.model_validate(updatedJob)

    async def deleteJob(job_id: str):
        deletedJob = await db.job.update(
            where={
                "jobId": job_id
            },
            data={
                "deletedAt": datetime.utcnow()
            },
            include={
                "department": True,
                "position": True
            }
        )
        if not deletedJob or deletedJob.deletedAt is not None:
            return None
        return JobData.model_validate(deletedJob)