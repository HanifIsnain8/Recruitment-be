from src.config.database import db
from src.schemas.jobSchema import JobCreate, JobUpdate, JobData
from typing import List, Optional
from datetime import datetime
from src.utils.date import getJobStatus

class jobService:
    async def createJob(job: JobCreate):
        newJob = await db.job.create(
            data=job.model_dump(),
            include={
                "department": True,
                "position": True
            }
        )
        job_dict = newJob.dict()
        job_dict["totalApplicants"] = 0
        job_dict["status"] = getJobStatus(newJob.startDate, newJob.endDate)
        return job_dict

    async def getAllJobs(filter: dict):
        where_clause = {"deletedAt": None}
        where_clause.update(filter)
        jobsList = await db.job.find_many(
            where=where_clause,
            include={
                "department": True,
                "position": True
            },
            order={
                "startDate": "desc"
            }
        )
        result = []
        for job in jobsList:
            totalApplicants = await db.application.count(
                where={"jobId": job.jobId}
            )
            job_dict = job.dict()
            job_dict["totalApplicants"] = totalApplicants
            job_dict["status"] = getJobStatus(job.startDate, job.endDate)
            result.append(job_dict)

        return result
    
    async def getAllJobsWithApplications(userId):
        jobsList = await db.job.find_many(
            where={
                "deletedAt": None
            },
            include={
                "department": True,
                "position": True,
                "applications": {
                    "where": {
                        "userId": userId
                    }
                },
            },
            order={
                "startDate": "desc"
            }
        )
        result = []

        for job in jobsList:
            totalApplicants = await db.application.count(
                where={"jobId": job.jobId}
            )
            job_dict = job.dict()
            job_dict["totalApplicants"] = totalApplicants
            job_dict["status"] = getJobStatus(job.startDate, job.endDate)
            result.append(job_dict)

        return result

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
        totalApplicants = await db.application.count(
            where={"jobId": job.jobId}
        )
        job_dict = job.dict()
        job_dict["totalApplicants"] = totalApplicants
        job_dict["status"] = getJobStatus(job.startDate, job.endDate)
        return job_dict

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
        result = []

        for job in jobsList:
            totalApplicants = await db.application.count(
                where={"jobId": job.jobId}
            )
            job_dict = job.dict()
            job_dict["totalApplicants"] = totalApplicants
            job_dict["status"] = getJobStatus(job.startDate, job.endDate)
            result.append(job_dict)

        return result