from pydantic_settings import BaseSettings, SettingsConfigDict
from functools import lru_cache


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    database_url: str = "postgresql+asyncpg://khalil:khalil@localhost:5432/khalil_oil"

    @property
    def async_database_url(self) -> str:
        url = self.database_url
        # Supabase / Render give plain postgresql:// — convert for asyncpg
        if url.startswith("postgres://"):
            url = url.replace("postgres://", "postgresql+asyncpg://", 1)
        elif url.startswith("postgresql://") and "+asyncpg" not in url:
            url = url.replace("postgresql://", "postgresql+asyncpg://", 1)
        return url
    secret_key: str = "change-me-in-production-use-openssl-rand-hex-32"
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 60

    autodev_api_key: str = ""
    allowed_origins: str = "*"  # comma-separated, e.g. https://my-app.netlify.app

    rate_limit_per_minute: int = 30


@lru_cache
def get_settings() -> Settings:
    return Settings()
