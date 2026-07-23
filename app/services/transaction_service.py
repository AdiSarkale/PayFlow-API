from decimal import Decimal
from sqlalchemy.ext.asyncio import AsyncSession


from app.models.transaction import Transaction
from app.models.Enums import TransactionStatus, TransactionTypes
from app.repositories.transaction_repo import TransactionRepository
from app.repositories.wallet_repository import WalletRepository
from app.core.exceptions import NoWalletExistsException, SelfTransferException, InsufficientBalanceException, CurrencyMissmatchException
from app.utils.transaction_reference import TransactionReferenceGenerator


class TransactionService:

    @staticmethod
    async def transfer_money(
        db: AsyncSession,
        sender_wallet,
        receiver_wallet_number: str,
        amount: Decimal,
        description: str | None = None
        ):
        try:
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

            await db.commit()

            return transaction
        except Exception:
            await db.rollback()
            raise
