from sqlalchemy.ext.asyncio import AsyncSession
from decimal import Decimal


from app.models.wallet import Wallet
from app.repositories.wallet_repository import WalletRepository
from app.repositories.auth_repository import AuthRepository
from app.core.exceptions import UserNotFoundException, WalletAlreadyExists, NoWalletExistsException
from app.core.waller_generator import WalletNumberGenerator
from app.models.Enums import WalletStatus, Currency

class WalletService:

    @staticmethod
    async def create_wallet(
        db: AsyncSession,
        user_id: int
        ) -> Wallet:
        try:
            user = await AuthRepository.get_by_id(db,user_id)

            if not user:
                raise UserNotFoundException()

            existing_wallet = await WalletRepository.get_by_user(db,user_id)

            if existing_wallet:
                raise WalletAlreadyExists()
            Wallet.balance = "0.00"
            wallet = Wallet(
                user_id = user_id,
                wallet_number =  await WalletNumberGenerator.generate(),
                currency = Currency.INR,
                balance = Decimal("0.00"),
                status= WalletStatus.ACTIVE
                )

            await WalletRepository.create(db,wallet)

            await db.commit()

            return wallet
        except Exception:
            await db.rollback()
            raise


    @staticmethod
    async def get_wallet_by_user(db:AsyncSession, user_id: int):
        try:
            wallet = await WalletRepository.get_by_user(db,user_id)

            if not wallet:
                raise NoWalletExistsException()

            return wallet
        except Exception:
            raise

    @staticmethod
    async def get_by_id(db: AsyncSession, id: int):
        try:
            wallet = await WalletRepository.get_by_id(db,id)

            if not wallet:
                raise NoWalletExistsException()

            return wallet
        except Exception:
            raise

    @staticmethod
    async def get_by_number(db: AsyncSession, wallet_id: str):
        try:
            wallet = await WalletRepository.get_by_wallet_number(db,wallet_id)

            if not wallet:
                raise NoWalletExistsException()

            return wallet
        except Exception:
            raise

    @staticmethod
    async def freeze_wallet(db: AsyncSession, user_id: int):

        try:
            wallet = await WalletRepository.get_by_user(db,user_id)

            if not wallet:
                raise NoWalletExistsException()

            wallet.status = WalletStatus.FROZEN

            await db.flush()

            await db.commit()

            await db.refresh(wallet)
            return wallet

        except Exception:
            await db.rollback()
            raise

    @staticmethod
    async def active_wallet(db: AsyncSession, user_id: int):

        try:
            wallet = await WalletRepository.get_by_user(db,user_id)

            if not wallet:
                raise NoWalletExistsException()

            wallet.status = WalletStatus.ACTIVE

            await db.flush()

            await db.commit()

            await db.refresh(wallet)
            return wallet

        except Exception:
            await db.rollback()
            raise

    @staticmethod
    async def close_wallet(db: AsyncSession, user_id: int):

        try:
            wallet = await WalletRepository.get_by_user(db,user_id)

            if not wallet:
                raise NoWalletExistsException()

            wallet.status = WalletStatus.CLOSED

            await db.flush()

            await db.commit()

            await db.refresh(wallet)
            return wallet

        except Exception:
            await db.rollback()
            raise
