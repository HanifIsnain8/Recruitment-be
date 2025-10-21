from src.config.database import db
from src.schemas.authSchema import RegisterRequest
from src.schemas.userSchema import UserPublic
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
        return user

    async def getUserbyEmail(email: str):
        user = await db.user.find_first(where={"email": email}, include={"profile": True})
        return user

    async def getUserbyId(id: str):
        user = await db.user.find_first(where={"userId": id}, include={"profile": True})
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
                "fullName": data.fullname,
                "address": data.address,
                "phoneNumber": data.phoneNumber,
            }
        )
        return new_user

    async def deleteUserbyId(user_id: str):
        deleted_user = await db.user.delete(where={"userId": user_id})
        return deleted_user

    async def updateUserbyId(user_id: str, data: dict):
        updated_user = await db.user.update(
            where={"userId": user_id},
            data=data
        )
        return updated_user