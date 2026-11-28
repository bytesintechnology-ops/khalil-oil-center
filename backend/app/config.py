from pydantic_settings import BaseSettings, SettingsConfigDict
from functools import lru_cache


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    database_url: str = "postgresql+asyncpg://khalil:khalil@localhost:5432/khalil_oil"
    secret_key: str = "change-me-in-production-use-openssl-rand-hex-32"
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 60

    autodev_api_key: str = ""

    rate_limit_per_minute: int = 30


@lru_cache
def get_settings() -> Settings:
    return Settings()
