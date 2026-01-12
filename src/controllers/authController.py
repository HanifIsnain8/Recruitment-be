from src.schemas.authSchema import RegisterRequest, RegisterResponse,LoginRequest,LoginResponse
from src.services.userService import userService
from src.utils.hash import verify_password
from src.utils.token import create_access_token,decode_access_token
from src.utils.response import successResponse, errorResponse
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
                return errorResponse(
                    message="User with this email or username already exists",
                    status_code=status.HTTP_409_CONFLICT
                )

        user = await userService.createUser(data)
        token = create_access_token({"sub": user.userId})
        email_sent = await send_verification_email(user.email, token)

        if not email_sent:
            return errorResponse(
                message="Failed to send verification email",
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR
            )

        return RegisterResponse(
            message="User registered successfully, please check your email to verify your account",
            status_code=status.HTTP_201_CREATED
        )

    async def login(data: LoginRequest):
        user = await userService.getUserbyEmail(data.email)
        if not user:
            return errorResponse(
                message="User not found",
                status_code=status.HTTP_404_NOT_FOUND
            )

        if not user.isVerified:
            return errorResponse(
                message="Email not verified",
                status_code=status.HTTP_401_UNAUTHORIZED
            )
        
        if not verify_password(data.password, user.password):
            return errorResponse(
                message="Incorrect password",
                status_code=status.HTTP_401_UNAUTHORIZED
            )

        employee = user.employee
        access_token = create_access_token({
            "sub": user.userId,
            "role": user.role,
            "department": employee.department.departmentName if employee and employee.department else None,
            "position": employee.position.positionName if employee and employee.position else None
        })
        user_data = UserPublic.model_validate(user)

        return LoginResponse(
            message="Login successful",
            data=user_data,
            access_token=access_token
        )

    async def verify_email(token: str):
        payload = decode_access_token(token)
        if not payload:
            return errorResponse(
                message="Invalid or expired token",
                status_code=status.HTTP_400_BAD_REQUEST
            )

        user_id = payload.get("sub")
        user = await userService.getUserbyId(user_id)
        if not user:
            return errorResponse(
                message="User not found",
                status_code=status.HTTP_404_NOT_FOUND
            )
        
        if user.isVerified:
            return successResponse(
                message="User already verified",
                status_code=status.HTTP_200_OK
            )

        await userService.updateUserbyId(user.userId, {"isVerified": True})

        return successResponse(
            message="Email verified successfully",
            status_code=status.HTTP_200_OK
        )
        
    async def resend_verification_email(email: str):
        user = await userService.getUserbyEmail(email)
        if not user:
            return errorResponse(
                message="User not found",
                status_code=status.HTTP_404_NOT_FOUND
            )

        if user.isVerified:
            return successResponse(
                message="User already verified",
                status_code=status.HTTP_200_OK
            )

        token = create_access_token({"sub": user.userId})
        email_sent = send_verification_email(user.email, token)

        if not email_sent:
            return errorResponse(
                message="Failed to send verification email",
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR
            )

        return successResponse(
            message="Verification email resent successfully",
            status_code=status.HTTP_200_OK
        )

