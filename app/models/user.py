from sqlalchemy import String, Boolean, DateTime, func
from sqlalchemy import Enum as SQLEnum
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.db.base import Base
from app.models.Enums import UserRole
from datetime import datetime
from typing import List



class User(Base):

    __tablename__ = 'users'

    id: Mapped[int] = mapped_column(primary_key=True)
    username: Mapped[str] = mapped_column(String(50),unique=True,nullable=False)
    email: Mapped[str] = mapped_column(String(255),unique=True,nullable=False)
    password: Mapped[str] = mapped_column(String(255),nullable=False)
    role: Mapped[UserRole] = mapped_column(SQLEnum(UserRole),default=UserRole.CUSTOMER)
    is_active: Mapped[bool] = mapped_column(Boolean,default=True)
    created_at: Mapped[datetime]= mapped_column(DateTime(timezone=True), server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), server_onupdate=func.now())

    wallet = relationship('Wallet', back_populates='user', uselist=False)
    idempotency_keys = relationship('Idempotency', back_populates='user', cascade=['all','delete-orphan'])

