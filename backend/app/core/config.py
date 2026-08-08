from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import SecretStr

class Settings(BaseSettings):
    """
    Application settings loaded from environment variables
    or a .env file.
    """

    # =====================================================
    # Application
    # =====================================================
    app_name: str = Field(default="MindForge")
    app_version: str = Field(default="0.1.0")
    app_env: str = Field(default="development")
    debug: bool = Field(default=True)

    # =====================================================
    # Server
    # =====================================================
    host: str = Field(default="127.0.0.1")
    port: int = Field(default=8000)

    # =====================================================
    # Database
    # =====================================================
    database_url: str

    # =====================================================
    # Logging
    # =====================================================
    log_level: str = Field(default="INFO")

    # =====================================================
    # Security
    # =====================================================
    secret_key: str
    algorithm: str = Field(default="HS256")
    access_token_expire_minutes: int = Field(default=30)

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )


    JWT_SECRET_KEY: SecretStr
    JWT_ALGORITHM: str = "HS256"

    ACCESS_TOKEN_EXPIRE_MINUTES: int = 15

    REFRESH_TOKEN_EXPIRE_DAYS: int = 1

    REFRESH_TOKEN_REMEMBER_ME_DAYS: int = 30

@lru_cache
def get_settings() -> Settings:
    """
    Returns a cached Settings instance.
    """
    return Settings()


settings = get_settings()