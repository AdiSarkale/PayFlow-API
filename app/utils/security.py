import bcrypt
from datetime import datetime, timedelta, timezone
from jose import jwt, JWTError
from app.core.config import settings
from app.core.exceptions import InvalidCredentialsException, UnAuthorizedAccessException
from app.services.redis_service import RedisService
import uuid

class PasswordHasher:

    @staticmethod
    def hash_password(password: str) -> str:

        hashed = bcrypt.hashpw(
            password.encode("utf-8"),
            bcrypt.gensalt()
            )

        return hashed.decode("utf-8")

    @staticmethod
    def verify_hash(password: str, hashed_password: str) -> bool:
        return bcrypt.checkpw(password.encode("utf-8"),hashed_password.encode("utf-8"))


class JWTManager:
    @staticmethod
    def create_access_token(user_id: int, role: str):

        now = datetime.now(timezone.utc)

        payload = {
            "sub" : str(user_id),
            "role": role,
            "type" : 'access',
            'iat' : now,
            "exp": datetime.now(timezone.utc) + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES),
            "jti" : str(uuid.uuid4())
        }

        token = jwt.encode(
            payload,
            settings.SECRET_KEY,
            algorithm=settings.ALGORITHM
            )

        return token

    @staticmethod
    def verify_token(token: str):
        try:
            payload = jwt.decode(token,settings.SECRET_KEY,algorithms=[settings.ALGORITHM])

            jti = payload['jti']

            blacklisted = RedisService.is_blacklisted(jti)

            if blacklisted:
                raise UnAuthorizedAccessException()

            return payload
        except JWTError as e:
            print(e)
            raise InvalidCredentialsException()

    @staticmethod
    async def get_jti(payload):

        return payload['jti']

    @staticmethod
    async def get_remaining_seconds(payload):

        exp = payload['exp']
        now = now = int(datetime.now(timezone.utc).timestamp())

        return exp-now

    @staticmethod
    async def get_user_id(payload):

        return payload['sub']

