from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    APP_NAME : str
    VERSION : str
    DEBUG : bool


    DATABASE_URL : str

    SECRET_KEY : str
    ALGORITHM : str

    REDIS_HOST: str = 'redis'
    REDIS_PORT : int = 6379
    REDIS_DB: int = 0

    ACCESS_TOKEN_EXPIRE_MINUTES : int

    model_config = SettingsConfigDict(
        env_file=".env",
        extra='ignore'
        )

settings = Settings()
