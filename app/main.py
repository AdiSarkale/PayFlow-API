from fastapi import FastAPI

from contextlib import asynccontextmanager

from sqlalchemy import text

from app.core.config import settings
from app.core.logging import logger
from app.core.redis import RedisManager
from app.db.session import SessionLocal
from app.db.connection import engine
from app.db.health import check_database
from app.core.handlers import register_exception_handlers

from app.api.v1 import api_router, wallet_router, transaction_router

@asynccontextmanager
async def lifespan(app: FastAPI):

    await RedisManager.connect()
    database_connected = check_database(engine)

    yield

    await RedisManager.disconnect()


app = FastAPI(
    title=settings.APP_NAME,
    version=settings.VERSION,
    description="Production-grade Digital Wallet Backend",
    lifespan = lifespan
)

register_exception_handlers(app)


app.include_router(api_router,prefix='/api/v1')
app.include_router(wallet_router,prefix='/api/v1')
app.include_router(transaction_router,prefix='/api/v1')

@app.get("/")
async def root():
    return {
        "message": "Welcome to PayFlow API"
    }


@app.get("/health")
async def health():

    try:
        async with SessionLocal() as session:
            await session.execute(text("SELECT 1"))

        database = "connected"

    except Exception:
        database = "disconnected"

    return {
        "status": "healthy",
        "database": database,
        "version": settings.VERSION,
    }


@app.get('/redis_test')
async def test_redis():

    await RedisManager.client.set(
        'framework',
        'FastAPI'
        )

    value = await RedisManager.client.get(
        'framework'
        )

    return {'redis' : value}
