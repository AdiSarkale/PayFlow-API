from app.core.redis import RedisManager


class RedisService:

    @staticmethod
    async def blacklist_token(
        jti: str,
        expire_in: int
        ):

        await RedisManager.client.setex(
            name = f'blacklisted:{jti}',
            time=expire_in,
            value='1'
            )


    @staticmethod
    async def is_blacklisted(jti: str) -> bool:

        value = await RedisManager.get(f'blacklisted:{jti}')


        return value is not None
