from sqlalchemy.ext.asyncio import create_async_engine
from app.core.config import settings

db = settings.DATABASE_URL

engine = create_async_engine(
    db,
    echo=settings.DEBUG,
    future=True
    )
