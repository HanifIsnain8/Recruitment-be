from datetime import datetime, time as time_cls
from src.config.database import db

class interviewService:
    async def createInterview(data):
        new_interview = await db.interview.create(
            data={
                "interviewType": data.interviewType,
                "scheduledAt": data.scheduledAt,
                "meetingLink": data.meetingLink,
                "application": {
                    "connect": {
                        "applicationId": data.applicationId
                    }
                }
            }
        )

        return new_interview
    
    async def getInterviewById(interview_id: str):
        return await db.interview.find_unique(
            where={
                "interviewId": interview_id
            }
        )
    

    async def updateInterview(interview_id: str, data):
        update_data = {}

        if data.interviewType is not None:
            update_data["interviewType"] = data.interviewType

        if data.scheduledAt is not None:
            update_data["scheduledAt"] = data.scheduledAt
            update_data["interviewStatus"] = "SCHEDULED"

        if data.meetingLink is not None:
            update_data["meetingLink"] = data.meetingLink

        if data.notes is not None:
            update_data["notes"] = data.notes

        updated_interview = await db.interview.update(
            where={"interviewId": interview_id},
            data=update_data
        )

        return updated_interview

    async def reviewInterview(interview_id: str, data):
        update_data = {}

        if data.notes is not None:
            update_data["notes"] = data.notes

        updated_interview = await db.interview.update(
            where={"interviewId": interview_id},
            data=update_data
        )

        return updated_interview
    
    async def changeInterviewStatus(interview_id: str, status: str):
        updated_interview = await db.interview.update(
            where={"interviewId": interview_id},
            data={
                "interviewStatus": status
            }
        )

        return updated_interview
    
    async def completeInterview(interview_id: str):
        updated_interview = await db.interview.update(
            where={"interviewId": interview_id},
            data={
                "interviewStatus": "COMPLETED"
            }
        )

        return updated_interview
    
    async def getAllInterviews():
        return await db.interview.find_many(
            where={
                "deletedAt": None
            },
            order={
                "scheduledAt": "desc"
            },
            include={
                "application": {
                    "include": {
                        "user": {
                            "include": {
                                "profile": True
                            }
                        },
                        "job": {
                            "include": {
                                "department": True,
                                "position": True
                            }
                        }
                    }
                }
            }
        )

    
    async def getInterviewsByUserId(user_id: str):
        return await db.interview.find_many(
            where={
                "application": {
                    "userId": user_id
                },
                "deletedAt": None
            },
            order={
                "scheduledAt": "desc"
            },
            include={
                "application": {
                    "include": {
                        "user": {
                            "include": {
                                "profile": True
                            }
                        },
                        "job": {
                            "include": {
                                "department": True,
                                "position": True
                            }
                        }
                    }
                }
            }
        )

    
    async def getInterviewsByJobId(job_id: str):
        return await db.interview.find_many(
            where={
                "application": {
                    "jobId": job_id
                },
                "deletedAt": None
            },
            order={
                "scheduledAt": "desc"
            },
            include={
                "application": {
                    "include": {
                        "user": {
                            "include": {
                                "profile": True
                            }
                        },
                        "job": {
                            "include": {
                                "department": True,
                                "position": True
                            }
                        }
                    }
                }
            },
        )
