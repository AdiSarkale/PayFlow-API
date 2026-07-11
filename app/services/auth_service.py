from sqlalchemy.ext.asyncio import AsyncSession

from app.repositories.auth_repository import AuthRepository
from app.models.user import User
from app.schemas.auth import RegisterRequest,LoginRequest,UserResponse
from app.utils.security import PasswordHasher
from app.core.exceptions import EmailAlreadyExistsException,UsernameAlreadyExistsException
from app.schemas.common import ApiResponse

class AuthService:

    @staticmethod
    async def create_user(
        db: AsyncSession,
        data: User
        ):

        existing_mail = await AuthRepository.get_by_mail(db,data.email)

        if existing_mail:
            raise EmailAlreadyExistsException()

        existing_username = await AuthRepository.get_by_username(db,data.username)

        if existing_username:
            raise UsernameAlreadyExistsException()

        hashed_password = PasswordHasher.hash_password(data.password)

        user = User(
            username = data.username,
            email = data.email,
            password = hashed_password
            )

        user = await AuthRepository.create(db,user)

        response = UserResponse.model_validate(user)

        return ApiResponse(success=False, message='User Registered Successfully', data=response)
