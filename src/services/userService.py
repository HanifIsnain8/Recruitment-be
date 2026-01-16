from src.config.database import db
from src.schemas.authSchema import RegisterRequest
import uuid
from src.utils.hash import hash_password

class userService:
    async def getUserbyEmailorUsername(email: str, username: str):
        user = await db.user.find_first(
            where={
                "OR": [
                    {"email": email},
                    {"username": username}
                ]
            }
        )
        if not user:
            return None
        return user

    async def getUserbyEmail(email: str):
        user = await db.user.find_first(
            where={"email": email}, 
            include={
                "profile": True,
                "employee": {
                    "include": {"department": True, "position": True}
                }
            })
        if not user:
            return None
        return user

    async def getUserbyId(id: str):
        user = await db.user.find_first(
            where={"userId": id}, 
            include={
                "profile": True,
                "employee": {
                    "include": {"department": True, "position": True}
                }
                })
        if not user:
            return None
        return user

    async def createUser(data: RegisterRequest):
        new_user = await db.user.create(
            data={
                "userId": str(uuid.uuid4()),
                "username": data.username,
                "email": data.email,
                "password": hash_password(data.password),
            }
        )
        await db.profile.create(
            data={
                "profileId": str(uuid.uuid4()),
                "userId": new_user.userId,
                "fullName": data.fullName,
                "address": data.address,
                "phoneNumber": data.phoneNumber,
            }
        )
        return new_user

    async def getAllApplicants():
        users = await db.user.find_many(
            where={
                "role" : "APPLICANT",
                "deletedAt": None},
            include={"profile": True})
        return users

    async def deleteUserbyId(user_id: str):
        deleted_user = await db.user.delete(where={"userId": user_id})
        return deleted_user

    async def updateUserbyId(user_id: str, data: dict):
        user_fields = {}
        profile_fields = {}

        user_allowed = ["username"]
        profile_allowed = ["fullName", "address", "phoneNumber"]

        for key, value in data.items():
            if key in user_allowed:
                user_fields[key] = value
            elif key in profile_allowed:
                profile_fields[key] = value

        if user_fields:
            await db.user.update(
                where={"userId": user_id},
                data=user_fields
            )

        if profile_fields:
            await db.profile.update_many(
                where={"userId": user_id},
                data=profile_fields
            )

        updated_user = await db.user.find_first(
            where={"userId": user_id},
            include={"profile": True}
        )
        return updated_user
    
    async def changePassword(user_id: str, password: str):
        await db.user.update(
            where={"userId": user_id},
            data={"password": hash_password(password)}
        )
        return True

    async def changeToEmployee(app,offer):
        job = app.job
        userId = app.user.userId
        employee = await db.employee.create(
            data={
                "departmentId": job.departmentId,
                "positionId": job.positionId,
                "joinDate": offer.startDate,
                "employmentType": job.jobType,
                "userId": userId
            }
        )
        await db.user.update(
            where={"userId": userId},
            data={"role": "EMPLOYEE"}
        )
        return employee