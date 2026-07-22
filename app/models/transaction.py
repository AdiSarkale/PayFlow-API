from app.db.base import Base
from app.models.Enums import Currency, TransactionTypes, TransactionStatus

from sqlalchemy.dialects.postgresql import ENUM as Enum
from sqlalchemy.orm import mapped_column, Mapped, relationship
from sqlalchemy import Integer, String, DECIMAL, DateTime, func, ForeignKey
from decimal import Decimal
from datetime import datetime


class Transaction(Base):

    __tablename__ = 'transactions'

    id: Mapped[int] = mapped_column(Integer,primary_key=True)
    reference: Mapped[str] = mapped_column(String(60),unique=True,index=True, nullable=False)
    sender_wallet_number : Mapped[str] = mapped_column(String(50), ForeignKey('wallet.wallet_number'),index=True, nullable=False)
    receiver_wallet_number : Mapped[str] = mapped_column(String(50), ForeignKey('wallet.wallet_number'),index=True, nullable=False)
    amount : Mapped[Decimal] = mapped_column(DECIMAL(18,2), nullable=False)
    currency: Mapped[Currency] = mapped_column(Enum(Currency,name='currency',create_type=False), default=Currency.INR, nullable=False)
    type: Mapped[TransactionTypes] = mapped_column(Enum(TransactionTypes), default=TransactionTypes.TRANSFER, nullable=False)
    status: Mapped[TransactionStatus] = mapped_column(Enum(TransactionStatus), default=TransactionStatus.PENDING,index=True, nullable=False)
    description: Mapped[str] = mapped_column(String(255), nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now(),index=True, nullable=False)
    updated_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now(), onupdate=func.now(), nullable=False)


    sender_wallet = relationship(
        'Wallet',
        foreign_keys=[sender_wallet_number],
        back_populates='sent_transactions'
        )

    receiver_wallet = relationship(
        'Wallet',
        foreign_keys=[receiver_wallet_number],
        back_populates='received_transactions'
        )
