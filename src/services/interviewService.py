from datetime import datetime, time as time_cls
from src.config.database import db

class interviewService:
    async def createInterview(data):
        date_dt = datetime.combine(data.interviewDate, time_cls(0, 0, 0))
        time_dt = datetime.combine(datetime(1970, 1, 1), data.interviewTime)

        new_interview = await db.interview.create(
            data={
                "zoomLink": data.zoomLink,
                "interviewDate": date_dt,
                "interviewTime": time_dt,
                "application": {
                    "connect": {"applicationId": data.applicationId}
                }
            }
        )

        return new_interview

    async def updateInterview(interview_id: str, data):
        update_data = {}
        if data.zoomLink is not None:
            update_data["zoomLink"] = data.zoomLink
        if data.interviewDate is not None:
            date_dt = datetime.combine(data.interviewDate, time_cls(0, 0, 0))
            update_data["interviewDate"] = date_dt
        if data.interviewTime is not None:
            time_dt = datetime.combine(datetime(1970, 1, 1), data.interviewTime)
            update_data["interviewTime"] = time_dt

        updated_interview = await db.interview.update(
            where={"interviewId": interview_id},
            data=update_data
        )

        return updated_interview
    
    async def getAllInterviews():
        interviews = await db.interview.find_many(
            where={
                "deletedAt": None,
            },
            order={
                "interviewDate": "desc"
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
        return interviews
    
    async def getInterviewsByUserId(user_id: str):
        interviews = await db.interview.find_many(
            where={
                "application": {
                    "userId": user_id
                },
                "deletedAt": None,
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
        return interviews