from src.schemas.authSchema import RegisterRequest, RegisterResponse,LoginRequest,LoginResponse
from src.services.userService import userService
from src.utils.hash import verify_password
from src.utils.token import create_access_token,decode_access_token
from src.utils.response import SuccessResponse, ErrorResponse
from src.utils.email import send_verification_email
from src.schemas.userSchema import UserPublic
from fastapi import status

class authController:

    async def register(data: RegisterRequest):
        existing_user = await userService.getUserbyEmailorUsername(data.email, data.username)
        if existing_user:
            if existing_user.isVerified == False:
                await userService.deleteUserbyId(existing_user.userId)
            else:
                return ErrorResponse(
                    message="Email or Username already exists",
                    status_code=status.HTTP_409_CONFLICT
                )

        user = await userService.createUser(data)
        token = create_access_token({"sub": user.userId})
        email_sent = send_verification_email(user.email, token)

        if not email_sent:
            return ErrorResponse(
                message="Failed to send verification email",
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR
            )

        return RegisterResponse(
            message="User registered successfully, please check your email to verify your account"
        )

    async def login(data: LoginRequest):
        user = await userService.getUserbyEmail(data.email)
        if not user:
            return ErrorResponse(
                message="User not found",
                status_code=status.HTTP_404_NOT_FOUND
            )

        if not user.isVerified:
            return ErrorResponse(
                message="User not verified",
                status_code=status.HTTP_403_FORBIDDEN
            )
        
        if not verify_password(data.password, user.password):
            return ErrorResponse(
                message="Incorrect password",
                status_code=status.HTTP_401_UNAUTHORIZED
            )

        access_token = create_access_token({"sub": user.userId, "role": user.role})
        user_data = UserPublic.model_validate(user)

        return LoginResponse(
            message="Login successful",
            data=user_data,
            access_token=access_token
        )

    async def verify_email(token: str):
        payload = decode_access_token(token)
        if not payload:
            return ErrorResponse(
                message="Invalid or expired token",
                status_code=status.
            HTTP_400_BAD_REQUEST)

        user_id = payload.get("sub")
        user = await userService.getUserbyId(user_id)
        if not user:
            return ErrorResponse(
                message="User not found",
                status_code=status.HTTP_404_NOT_FOUND
            )
        
        if user.isVerified:
            return SuccessResponse(
                message="User already verified",
                status_code=status.HTTP_200_OK
            )

        await userService.updateUserbyId(user.userId, {"isVerified": True})

        return SuccessResponse(
            message="Email verified successfully"
        )
        
    async def resend_verification_email(email: str):
        user = await userService.getUserbyEmail(email)
        if not user:
            return ErrorResponse(
                message="User not found",
                status_code=status.HTTP_404_NOT_FOUND
            )

        if user.isVerified:
            return SuccessResponse(
                message="User already verified",
                status_code=status.HTTP_200_OK
            )

        token = create_access_token({"sub": user.userId})
        email_sent = send_verification_email(user.email, token)

        if not email_sent:
            return ErrorResponse(
                message="Failed to send verification email",
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR
            )

        return SuccessResponse(
            message="Verification email resent successfully"
        )

