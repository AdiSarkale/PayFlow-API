import redis.asyncio as redis

from app.core.config import settings


class RedisManager:

    client : redis.Redis | None = None


    @classmethod
    async def connect(cls):


        cls.client = redis.Redis(
            host = settings.REDIS_HOST,
            port = settings.REDIS_PORT,
            db = settings.REDIS_DB,
            decode_responses = True
            )

        await cls.client.ping()

        print('Redis Connected')

    @classmethod
    async def disconnect(cls):

        if cls.client():
            await cls.client.aclose()
