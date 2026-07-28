from decimal import Decimal
from sqlalchemy.ext.asyncio import AsyncSession
from datetime import datetime, timezone, timedelta
from sqlalchemy.exc import IntegrityError


from app.models.transaction import Transaction
from app.models.Enums import TransactionStatus, TransactionTypes
from app.repositories.transaction_repo import TransactionRepository
from app.repositories.wallet_repository import WalletRepository

from app.core.exceptions import (NoWalletExistsException,
                                    SelfTransferException,
                                    InsufficientBalanceException,
                                    CurrencyMissmatchException,
                                    IdempotencyConflictException,
                                    IdempotencyKeyException,
                                    PreviousRequestFailedException,
                                    RequestAlreadyProcessingException)


from app.utils.transaction_reference import TransactionReferenceGenerator
from app.core.hash_generator import HashGenerator
from app.repositories.idempotency_repo import IdempotencyRepository
from app.models.Enums import IdempotencyStatus
from app.models.idempotency import Idempotency
from app.repositories.redis_repository import RedisRepository


class TransactionService:

    @staticmethod
    async def transfer_money(
        db: AsyncSession,
        sender_wallet,
        receiver_wallet_number: str,
        amount: Decimal,
        idempotency_key : str,
        description: str | None = None,
        ):
        try:

            request_hash = await HashGenerator.generate(
                f'{sender_wallet.wallet_number}:'
                f'{receiver_wallet_number}:'
                f'{amount}'
                )

            record = await IdempotencyRepository.get_by_key(db,idempotency_key)

            if record:

                if record.user_id != sender_wallet.user_id:
                    raise IdempotencyKeyException()

                if record.request_hash != request_hash:
                    raise IdempotencyConflictException()

                if record.status == IdempotencyStatus.SUCCESS:
                    transaction = await TransactionRepository.get_by_reference(db,record.transaction_reference)

                    return transaction

                if record.status == IdempotencyStatus.PROCESSING and record.updated_at < datetime.now(timezone.utc) - timedelta(minutes=2):
                    record.status = IdempotencyStatus.FAILED
                    await db.flush()
                    raise PreviousRequestFailedException()

                if record.status == IdempotencyStatus.PROCESSING:
                    raise RequestAlreadyProcessingException()

                if record.status == IdempotencyStatus.FAILED:
                    raise PreviousRequestFailedException()

            try:
                record = await IdempotencyRepository.create(
                    db,
                    Idempotency(
                        key=idempotency_key,
                        user_id = sender_wallet.user_id,
                        request_hash = request_hash,
                        status = IdempotencyStatus.PROCESSING
                        )
                    )
            except IntegrityError:
                await db.rollback()
            receiver = await WalletRepository.get_by_wallet_number(db,receiver_wallet_number)

            if receiver is None:
                raise NoWalletExistsException()

            first_id = min(sender_wallet.id, receiver.id)
            second_id = max(sender_wallet.id, receiver.id)


            first_wallet = await WalletRepository.lock_wallet(db,first_id)
            second_wallet = await WalletRepository.lock_wallet(db,second_id)


            if first_wallet.id == sender_wallet.id:
                sender = first_wallet
                receiver = second_wallet
            else:
                sender = second_wallet
                receiver = first_wallet


            if sender.id == receiver.id:
                raise SelfTransferException()

            if sender.balance < amount:
                raise InsufficientBalanceException()

            if sender.currency != receiver.currency:
                raise CurrencyMissmatchException()


            sender.balance -= amount
            receiver.balance += amount

            await db.flush()


            transaction = Transaction(
                reference =  TransactionReferenceGenerator.generate(),
                sender_wallet_number = sender.wallet_number,
                receiver_wallet_number = receiver.wallet_number,
                amount = amount,
                currency = sender.currency,
                type = TransactionTypes.TRANSFER,
                status = TransactionStatus.SUCCESS,
                description = description
                )


            await TransactionRepository.create(db,transaction)

            await IdempotencyRepository.mark_success(db,record,transaction.reference)
            await db.commit()

            await RedisRepository.delete(f'wallet:user_id:{sender.user_id}')
            await RedisRepository.delete(f'wallet:user_id:{receiver.user_id}')

            return transaction
        except Exception:
            await db.rollback()
            raise
