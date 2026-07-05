"""
Central application configuration.

All configuration values are loaded from environment variables
or fallback to safe defaults.

The application should access configuration only through the
global `settings` instance defined at the bottom of this module.
"""

from pathlib import Path

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    APP_NAME: str = "Kitchen Assistant"
    APP_VERSION: str = "0.1.0"

    HOST: str = "127.0.0.1"
    PORT: int = 8080

    DEBUG: bool = True

    DATABASE_PATH: Path = Path("data/kitchen_assistant.db")

    LOG_LEVEL: str = "INFO"

    DEFAULT_LANGUAGE: str = "en-US"

    MAX_RECIPE_RESULTS: int = Field(default=10, ge=1, le=100)


settings = Settings()