from datetime import datetime
from src.services.interviewService import interviewService
from src.services.applicationService import applicationService
from src.schemas.interviewSchema import InterviewData, InterviewDetailData
from src.utils.response import errorResponse, successResponse
from src.utils.email import send_interview_schedule_email, send_interview_reschedule_email
from src.utils.date import splitDatetime, to_wib

class interviewController:

    async def createInterview(data):
        app = await applicationService.getApplicationById(data.applicationId)
        if not app:
            return errorResponse("Application not found", 404)

        if app.status in ["REJECTED", "ACCEPTED"]:
            return errorResponse(
                "Cannot schedule interview for rejected or accepted application",
                400
            )

        await applicationService.updateApplicationStatus(
            data.applicationId, "INTERVIEW"
        )

        result = await interviewService.createInterview(data)
        if not result:
            return errorResponse("Failed to create interview", 500)

        dt_wib = to_wib(result.scheduledAt)
        interview_date, interview_time = splitDatetime(dt_wib)

        email_sent = await send_interview_schedule_email(
            to_email=app.user.email,
            job_title=app.job.title,
            fullname=app.user.profile.fullName,
            interview_link=result.meetingLink,
            interview_date=interview_date,
            interview_time=interview_time,
            Agenda=result.interviewType
        )

        if not email_sent:
            return errorResponse(
                "Failed to send interview schedule email",
                500
            )

        return successResponse(
            data=InterviewData.model_validate(result),
            message="Interview created successfully",
            status_code=201
        )
    
    async def updateInterview(interview_id: str, data):
        interview = await interviewService.getInterviewById(interview_id)
        if not interview:
            return errorResponse("Interview not found", 404)

        app = await applicationService.getApplicationById(interview.applicationId)
        if not app:
            return errorResponse("Application not found", 404)

        if app.status in ["REJECTED", "ACCEPTED"]:
            return errorResponse(
                "Cannot reschedule interview for rejected or accepted application",
                400
            )

        result = await interviewService.updateInterview(interview_id, data)
        if not result:
            return errorResponse("Interview not found", 404)
        
        dt_wib = to_wib(result.scheduledAt)
        interview_date, interview_time = splitDatetime(dt_wib)

        await send_interview_reschedule_email(
            to_email=app.user.email,
            job_title=app.job.title,
            fullname=app.user.profile.fullName,
            interview_link=result.meetingLink,
            interview_date=interview_date,
            interview_time=interview_time,
            Agenda=result.interviewType
        )

        return successResponse(
            data=InterviewData.model_validate(result),
            message="Interview updated successfully",
            status_code=200
        )
    
    async def getAllInterviews(user_id: str | None = None, job_id: str | None = None):
        try:
            filter = {}
            if user_id:
                filter["application"] = {"userId": user_id}

            if job_id:
                if "application" in filter:
                    filter["application"]["jobId"] = job_id
                else:
                    filter["application"] = {"jobId": job_id}
            interviews = await interviewService.getAllInterviews(filter)

            return successResponse(
                message="Interviews retrieved successfully",
                data=[
                    InterviewDetailData.model_validate(i)
                    for i in interviews
                ],
                status_code=200
            )
        except Exception as e:
            return errorResponse(str(e))

    async def reviewInterview(interview_id: str, data):
        interview = await interviewService.getInterviewById(interview_id)
        if not interview:
            return errorResponse("Interview not found", 404)

        updated_interview = await interviewService.reviewInterview(interview_id, data)
        return successResponse(
            data=InterviewData.model_validate(updated_interview),
            message="Interview reviewed successfully",
            status_code=200
        )
    
    async def rescheduleRequest(interview_id: str):
        interview = await interviewService.getInterviewById(interview_id)
        if not interview:
            return errorResponse("Interview not found", 404)
            
        
        if interview.interviewStatus in ["COMPLETED", "CANCELED"]:
            return errorResponse(
                "Interview cannot be rescheduled",
                400
            )
        
        if interview.interviewStatus == "RESCHEDULE_REQUESTED":
            return errorResponse(
                "Reschedule already requested",
                400
            )
        
        updated = await interviewService.changeInterviewStatus(interview_id, "RESCHEDULE_REQUESTED")
        if not updated:
            return errorResponse("Failed to request reschedule", 500)

        return successResponse(
            message="Reschedule request sent successfully",
            status_code=200
        )

    async def completeInterview(interview_id: str):
        interview = await interviewService.getInterviewById(interview_id)
        if not interview:
            return errorResponse("Interview not found", 404)

        updated_interview = await interviewService.completeInterview(interview_id)
        return successResponse(
            data=InterviewData.model_validate(updated_interview),
            message="Interview completed successfully",
            status_code=200
        )

    async def getInterviewsByUserId(user_id: str):
        interviews = await interviewService.getInterviewsByUserId(user_id)

        return successResponse(
            message="Interviews retrieved successfully",
            data=[
                InterviewDetailData.model_validate(i)
                for i in interviews
            ],
            status_code=200
        )
