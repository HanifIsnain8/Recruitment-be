from src.config.database import db
from datetime import datetime

class StatsService:
    async def get_admin_stats():
        now = datetime.utcnow()

        total_job = await db.job.count(
            where={"deletedAt": None}
        )

        job_open = await db.job.count(
            where={
                "deletedAt": None,
                "endDate": {"gte": now}
            }
        )

        job_closed = await db.job.count(
            where={
                "deletedAt": None,
                "endDate": {"lt": now}
            }
        )

        total_applicants = await db.user.count(
            where={
                "deletedAt": None,
                "role": "APPLICANT"
            }
        )

        return {
            "totalJob": total_job,
            "jobOpen": job_open,
            "jobClosed": job_closed,
            "totalApplicants": total_applicants
        }


    async def get_application_status_stats():
        statuses = [
            "APPLIED",
            "INTERVIEW",
            "OFFERED",
            "ACCEPTED",
            "REJECTED"
        ]

        return [
            {
                "name": status.capitalize(),
                "value": await db.application.count(
                    where={
                        "deletedAt": None,
                        "status": status
                    }
                )
            }
            for status in statuses
        ]
