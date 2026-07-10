from sqlalchemy.ext.asyncio import async_sessionmaker, AsyncSession
from app.db.connection import engine

SessionLocal = async_sessionmaker(engine,class_=AsyncSession,expire_on_commit=False)

async def get_db():
    async with SessionLocal as session:
        yield session


