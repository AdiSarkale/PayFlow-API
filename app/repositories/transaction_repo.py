from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.models.transaction import Transaction

class TransactionRepository:

    @staticmethod
    async def create(
        db: AsyncSession,
        transaction: Transaction) -> Transaction:
        db.add(transaction)
        await db.flush()
        await db.refresh(transaction)

        return transaction


    @staticmethod
    async def get_by_id(
        db: AsyncSession,
        transaction_id: int) -> Transaction | None:
        return await db.get(Transaction,transaction_id)

    @staticmethod
    async def get_by_reference(
        db: AsyncSession,
        reference_number: int) -> Transaction | None:

        stmt = (
            select(Transaction)
            .where(Transaction.reference == reference_number)
            )
        query = await db.execute(stmt)

        return query.scalar_one_or_none()

    @staticmethod
    async def get_wallet_transactions(
        db: AsyncSession,
        wallet_number: str,
        limit: int = 20,
        offset: int = 0,
        ):

        stmt = (
            select(Transaction)
            .where((Transaction.sender_wallet_number == wallet_number)|(Transaction.receiver_wallet_number == wallet_number))
            .order_by(Transaction.created_at.desc())
            .offset(offset)
            .limit(limit)
            )

        print("THIS IS THE STMT :",stmt)

        result = await db.execute(stmt)

        return result.scalars().all()

    @staticmethod
    async def update_status(
        db: AsyncSession,
        transaction: Transaction,
        status
    ) -> Transaction:

        transaction.status = status

        await db.flush()
        await db.refresh(transaction)

        return transaction
