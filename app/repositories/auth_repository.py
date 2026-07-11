from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.user import User

class AuthRepository:

    @staticmethod
    async def create(
        db: AsyncSession,
        user: User) -> User:

        db.add(user)
        await db.commit()
        await db.refresh(user)
        return user

    @staticmethod
    async def get_by_mail(
        db: AsyncSession,
        email:str
        ):

        statement = select(User).where(User.email == email)
        query = await db.execute(statement)
        return query.scalar_one_or_none()

    @staticmethod
    async def get_by_username(
        db: AsyncSession,
        username: str
        ):

        statement = select(User).where(User.username == username)
        query = await db.execute(statement)
        return query.scalar_one_or_none()

    @staticmethod
    async def get_by_id(
        db:AsyncSession,
        id: str
        ):
        statement= select(User).where(User.id == id)
        query = await db.execute(statement)
        return query.scalar_one_or_none()

    @staticmethod
    async def deactivate(
        db:AsyncSession,
        user: User
        ):
        user.is_active = False
        await db.commit()
        await db.refresh(user)
        return user
