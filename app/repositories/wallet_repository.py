from sqlalchemy import select
from sqlalchemy.orm import selectinload
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.wallet import Wallet


class WalletRepository:

    @staticmethod
    async def create(
        db: AsyncSession,
        wallet: Wallet
        ) -> Wallet:

        db.add(wallet)
        await db.commit()
        await db.refresh(wallet)

    @staticmethod
    async def get_by_id(
        db: AsyncSession,
        id: int
        ):

        return await db.get(Wallet,id)

    @staticmethod
    async def get_by_wallet_number(
        db: AsyncSession,
        wallet_number: str
        ):

        stmt = (
            select(Wallet)
            .where(Wallet.wallet_number == wallet_number)
            )
        result = await db.execute(stmt)

        return result.scalar_one_or_none()

    @staticmethod
    async def get_by_user(
        db: AsyncSession,
        user_id : int
        ):

        stmt = (
            select(Wallet)
            .where(Wallet.user_id == user_id)
            )

        result = await db.execute(stmt)
        return result.scalar_one_or_none()

    @staticmethod
    async def update_wallet(
        db: AsyncSession,
        wallet: Wallet):

        await db.flush()
        await db.refresh(wallet)
        return wallet


    @staticmethod
    async def lock_wallet(
        db: AsyncSession,
        wallet_id : int) -> Wallet | None:

        stmt = (
            select(Wallet)
            .where(Wallet.id == wallet_id)
            .with_for_update()
            )

        result = await db.execute(stmt)

        return result.scalar_one_or_none()


    @staticmethod
    async def lock_wallet_by_number(
        db: AsyncSession,
        wallet_number: str) -> Wallet | None:

        stmt = (
            select(Wallet)
            .where(Wallet.id == wallet_number)
            .with_for_update()
            )

        result = await db.execute(stmt)

        return result.scalar_one_or_none()

    @staticmethod
    async def update_balance(
        db: AsyncSession,
        wallet: Wallet,
        new_balance) -> Wallet:

        wallet.balance = new_balance

        await db.flush()
        await db.refresh(wallet)

        return wallet
