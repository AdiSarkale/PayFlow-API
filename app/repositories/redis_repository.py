from app.core.redis import RedisManager


class RedisRepository:

    @staticmethod
    async def set(
        key: str,
        value: str,
        ttl: int
        ):

        if ttl:
            await RedisManager.client.setex(
                key,
                ttl,
                value
                )
        else:
            await RedisManager.client,set(
                key,
                value
                )

    @staticmethod
    async def get(
        key: str
        ):

        return await RedisManager.client.get(key)

    @staticmethod
    async def delete(
        key: str
        ):

        return await RedisManager.client.delete(key)

    @staticmethod
    async def exists(
        key: str
        )-> bool:

        return await RedisManager.client.exists(key) == 1
