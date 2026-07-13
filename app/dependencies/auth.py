from fastapi.security import OAuth2PasswordBearer
from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List

from app.db.session import get_db
from app.utils.security import JWTManager
from app.repositories.auth_repository import AuthRepository
from app.core.exceptions import InvalidTokenException, UserNotFoundException, UserInactiveException, PermissionDeniedException
from app.models.Enums import UserRole

oauth2_scheme = OAuth2PasswordBearer(tokenUrl ='/api/v1/auth/authorize')


async def get_current_user(
    token: str =  Depends(oauth2_scheme),
    db: AsyncSession = Depends(get_db)):

    print(token)
    payload = JWTManager.verify_token(token)

    user_id = int(payload.get('sub'))
    if user_id is None:
        raise InvalidTokenException()

    user = await AuthRepository.get_by_id(db, user_id)
    if not user:
        raise UserNotFoundException()
    if not user.is_active:
        raise UserInactiveException()

    return user

async def require_roles(roles : List[UserRole]):

    async def role_checker(
        current_user = Depends(get_current_user)):
        if current_user.role not in roles:
            raise PermissionDeniedException()
        return current_user

    return role_checker
