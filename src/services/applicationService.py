from src.config.database import db
from src.schemas.applicationSchema import ApplicationCreate, ApplicationUpdate

class applicationService:
    async def createApplication(application: ApplicationCreate):
        exiistingApplication = await db.application.find_first(
            where={
                "userId": application.userId,
                "jobId": application.jobId,
                "deletedAt": None
            },
        )
        if exiistingApplication:
            return None
        newApplication = await db.application.create(
            data=application.model_dump(),
            
        )
        return newApplication
    
    async def getAllApplications(filter: dict):
        applications = await db.application.find_many(
            where={
                "deletedAt": None,
                **filter
            },
            include={
                "user": {
                    "include": { 
                        "profile": True }
                },}
        )
        return applications
    
    async def getApplicationById(application_id: str):
        application = await db.application.find_first(
            where={
                "applicationId": application_id,
                "deletedAt": None
            },
            include={
                "job": {
                    "include": {
                        "department": True,
                        "position": True
                    }
                },
                "user": {
                    "include": { 
                        "profile": True }
                }
            }
        )
        if not application:
            return None
        return application
    
    async def getApplicationsByJobId(job_id: str):
        applications = await db.application.find_many(
            where={
                "jobId": job_id,
                "deletedAt": None
            },
            include={
                "user": {
                    "include": { 
                        "profile": True }
                },}
        )
        if not applications:
            return None
        return applications
    
    async def updateApplicationStatus(application_id: str, status: str):
        updatedApplication = await db.application.update(
            where={
                "applicationId": application_id
            },
            data={
                "status": status
            }
        )
        if not updatedApplication:
            return None
        return updatedApplication
    
    async def rejectApplication(application_id: str, reasonRejection: str):
        updatedApplication = await db.application.update(
            where={ "applicationId": application_id },
            data={
                "status": "REJECTED",
                "reasonRejection": reasonRejection
            }
        )
        return updatedApplication
