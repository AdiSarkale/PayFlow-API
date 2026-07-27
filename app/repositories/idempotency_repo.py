from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession


from app.models.idempotency import Idempotency
from app.models.Enums import IdempotencyStatus



class IdempotencyRepository:

    @staticmethod
    async def get_by_key(
        db: AsyncSession,
        key: str
        ) -> Idempotency | None:

        stmt = (
            select(Idempotency)
            .where(Idempotency.key == key)
            )

        result = await db.execute(stmt)

        return result.scalar_one_or_none()

    @staticmethod
    async def create(
        db: AsyncSession,
        idem: Idempotency
        ) -> Idempotency:
        db.add(idem)
        await db.flush()
        await db.refresh(idem)

        return idem


    @staticmethod
    async def mark_success(
        db: AsyncSession,
        idem: Idempotency,
        reference: str
        )->Idempotency | None:

        idem.status = IdempotencyStatus.SUCCESS
        idem.transaction_reference = reference

        await db.flush()

        return idem

    @staticmethod
    async def mark_failed(
        db: AsyncSession,
        idem: Idempotency
        )->Idempotency | None:

        idem.status = IdempotencyStatus.FAILED

        await db.flush()

        return idem


    @staticmethod
    async def del_idem(
        db: AsyncSession,
        idem: Idempotency
        ):

        await db.delete(idem)
        await db.flush()
