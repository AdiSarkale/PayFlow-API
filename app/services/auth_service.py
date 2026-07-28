from sqlalchemy.ext.asyncio import AsyncSession

from app.repositories.auth_repository import AuthRepository
from app.models.user import User
from app.schemas.auth import RegisterRequest,LoginRequest,UserResponse, LoginResponse
from app.utils.security import PasswordHasher, JWTManager
from app.core.exceptions import EmailAlreadyExistsException,UsernameAlreadyExistsException, InvalidCredentialsException, UserInactiveException
from app.core.redis import RedisManager
from app.schemas.common import ApiResponse
from datetime import datetime, timezone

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

        return ApiResponse(success=True, message='User Registered Successfully', data=response)

    @staticmethod
    async def login(db: AsyncSession, data: LoginRequest) -> LoginRequest:
        user = await AuthRepository.get_by_mail(db,data.email)

        if not user:
            raise InvalidCredentialsException()

        is_valid = PasswordHasher.verify_hash(data.password, user.password)

        if not is_valid:
            raise InvalidCredentialsException()

        if not user.is_active:
            raise UserInactiveException()

        token = JWTManager.create_access_token(user.id,user.role.value)


        return LoginResponse(access_token=token,token_type= "Bearer")

    @staticmethod
    async def logout(token: str):
        payload = JWTManager.decode(token)

        jti = payload['jti']
        exp = payload['exp']

        now = int(datetime.now(timezone.utc).timestamp())

        expire_in = exp - now


        await RedisManager.client.set(
            jti,expire_in )

        return True
