from sqlalchemy.ext.asyncio import create_async_engine

db = "DATABASE_URL"

engine = create_async_engine(
    db,
    echo=True
    )
