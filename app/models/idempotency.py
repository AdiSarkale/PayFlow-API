from app.db.base import Base
from app.models.Enums import IdempotencyStatus


from sqlalchemy.dialects.postgresql import ENUM as SQLEnum
from sqlalchemy.orm import mapped_column , Mapped, relationship
from sqlalchemy import String, Integer, DateTime, ForeignKey, func
from datetime import datetime

class Idempotency(Base):

    __tablename__ = 'idempotency_keys'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, nullable=False)
    key: Mapped[str] = mapped_column(String(255), unique=True, nullable=False, index=True)
    user_id : Mapped[int] = mapped_column(ForeignKey('users.id'), nullable=False, index=True)
    request_hash : Mapped[str] = mapped_column(String(255),nullable=False)
    transaction_reference: Mapped[str] = mapped_column(String(255),nullable=True)
    status: Mapped[IdempotencyStatus] = mapped_column(SQLEnum(IdempotencyStatus, name='idempotencystatus',create_type=False), nullable=False, default=IdempotencyStatus.PROCESSING)
    created_at : Mapped[datetime] = mapped_column(DateTime, server_default=func.now())
    updated_at : Mapped[datetime] = mapped_column(DateTime, server_default=func.now(), onupdate=func.now())

    user = relationship('User', back_populates='idempotency_keys')

