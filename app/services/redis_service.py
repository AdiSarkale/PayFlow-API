from app.repositories.redis_repository import RedisRepository


class RedisService:

    @staticmethod
    async def blacklist_token(
        jti: str,
        expire_in: int
        ):

        await RedisRepository.set(
            name = f'blacklisted:{jti}',
            time=expire_in,
            value='1'
            )


    @staticmethod
    async def is_blacklisted(jti: str) -> bool:

        value = await RedisRepository.get(f'blacklisted:{jti}')


        return value is not None
