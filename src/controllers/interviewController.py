from datetime import datetime
from src.services.interviewService import interviewService
from src.services.applicationService import applicationService
from src.schemas.interviewSchema import InterviewData, InterviewDetailData
from src.utils.response import errorResponse, successResponse
from src.utils.email import send_interview_schedule_email, send_interview_reschedule_email

class interviewController:

    async def createInterview(data):
        app = await applicationService.getApplicationById(data.applicationId)
        if not app:
            return errorResponse(
                message="Application not found",
                status_code=404
            )
        
        if app.status == "REJECTED" or app.status == "ACCEPTED":
            return errorResponse(
                message="Cannot schedule interview for rejected or accepted application",
                status_code=400
            )
        
        changed_app = await applicationService.updateApplicationStatus(
            data.applicationId, "REVIEWED"
        )
        
        result = await interviewService.createInterview(data)
        if isinstance(result.interviewDate, datetime):
            result.interviewDate = result.interviewDate.date()

        if isinstance(result.interviewTime, datetime):
            t = result.interviewTime.time()
            t = t.replace(tzinfo=None)
            result.interviewTime = t

        email_sent=  await send_interview_schedule_email(
            to_email=app.user.email,
            job_title=app.job.title,
            fullname=app.user.profile.fullName,
            interview_link=result.zoomLink,
            interview_date=result.interviewDate,
            interview_time=result.interviewTime
        )

        if not email_sent:
            return errorResponse(
                message="Failed to send interview schedule email",
                status_code=500
            )

        return successResponse(
            data=InterviewData.model_validate(result),
            message="Interview created successfully",
            status_code=201
        )
    
    async def updateInterview(interview_id: str, data):
        app = await applicationService.getApplicationById(data.applicationId)
        if not app:
            return errorResponse(
                message="Application not found",
                status_code=404
            )
        
        if app.status == "REJECTED" or app.status == "ACCEPTED":
            return errorResponse(
                message="Cannot Reschedule interview for rejected or accepted application",
                status_code=400
            )
        
        result = await interviewService.updateInterview(interview_id, data)
        if isinstance(result.interviewDate, datetime):
            result.interviewDate = result.interviewDate.date()

        if isinstance(result.interviewTime, datetime):
            t = result.interviewTime.time()
            t = t.replace(tzinfo=None)
            result.interviewTime = t

        email_send= await send_interview_reschedule_email(
            to_email=app.user.email,
            job_title=app.job.title,
            fullname=app.user.profile.fullName,
            interview_link=result.zoomLink,
            interview_date=result.interviewDate,
            interview_time=result.interviewTime
        )

        if not result:
            return errorResponse(
                message="Interview not found",
                status_code=404
            )
        


        return successResponse(
            data=InterviewData.model_validate(result),
            message="Interview updated successfully",
            status_code=200
        )
    
    async def getAllInterviews():
        interviews = await interviewService.getAllInterviews()
        for interview in interviews:
            if isinstance(interview.interviewDate, datetime):
                interview.interviewDate = interview.interviewDate.date()

            if isinstance(interview.interviewTime, datetime):
                t = interview.interviewTime.time()
                t = t.replace(tzinfo=None)
                interview.interviewTime = t

        return successResponse(
            message="Interviews retrieved successfully",
            data=[InterviewDetailData.model_validate(interview) for interview in interviews],
            status_code=200
        )

    async def getInterviewsByUserId(user_id: str):
        interviews = await interviewService.getInterviewsByUserId(user_id)
        if not interviews:
            return errorResponse(
                message="No interviews found for the user",
                status_code=404
            )
        
        for interview in interviews:
            if isinstance(interview.interviewDate, datetime):
                interview.interviewDate = interview.interviewDate.date()

            if isinstance(interview.interviewTime, datetime):
                t = interview.interviewTime.time()
                t = t.replace(tzinfo=None)
                interview.interviewTime = t

        return successResponse(
            message="Interviews retrieved successfully",
            data=[InterviewDetailData.model_validate(interview) for interview in interviews],
            status_code=200
        )