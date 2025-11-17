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
        return newJob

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
        return jobsList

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
        return job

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
        return updatedJob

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
        return deletedJob
    
    async def getJobsUserApplied(user_id: str):
        jobsList = await db.job.find_many(
            where={
                "applications": {
                    "some": {
                        "userId": user_id,
                        "deletedAt": None
                    }
                },
                "deletedAt": None
            },
            include={
                "department": True,
                "position": True,
                "applications": {
                    "where": {
                        "userId": user_id,
                        "deletedAt": None
                    },
                }
            }
        )
        if not jobsList:
            return None
        return jobsList