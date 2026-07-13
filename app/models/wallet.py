from app.db.base import Base
from sqlalchemy import Integer, String, Numeric, DateTime, func, ForeignKey, Enum as SQLEnum
from sqlalchemy.orm import Mapped, mapped_column, relationship
from datetime import datetime

from app.models.Enums import Currency, WalletStatus


class Wallet(Base):

    __tablename__ = 'wallet'

    id: Mapped[int] = mapped_column(Integer,primary_key=True)
    wallet_number : Mapped[str] = mapped_column(String(30), unique=True,nullable=False)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"),nullable=False)
    currency: Mapped[Currency] = mapped_column(SQLEnum(Currency), default=Currency.INR,nullable=False)
    balance: Mapped[Numeric] = mapped_column(Numeric(18,2),nullable=False, default=0)
    status : Mapped[WalletStatus] = mapped_column(SQLEnum(WalletStatus), nullable=False, default=WalletStatus.ACTIVE)
    created_at: Mapped[datetime] = mapped_column(DateTime, nullable=False, server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(DateTime, nullable=False, server_default=func.now(), onupdate=func.now())


    user = relationship("User", back_populates='wallet')

