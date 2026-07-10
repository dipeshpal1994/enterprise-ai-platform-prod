"""
Application configuration.

This module provides the central configuration for the Enterprise AI Platform.

Configuration is loaded from environment variables using Pydantic Settings,
following the Twelve-Factor App methodology. The resulting `settings`
singleton should be imported throughout the application instead of reading
environment variables directly.

Example:
    from app.core.config import settings

    print(settings.app_name)
    print(settings.database_url)
"""

from functools import lru_cache

from pydantic import Field, computed_field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    #
    # -------------------------------------------------------------------------
    # Application
    # -------------------------------------------------------------------------
    #

    app_name: str = Field(
        default="Enterprise AI Platform",
        description="Application name.",
    )

    app_env: str = Field(
        default="development",
        description="Current application environment.",
    )

    debug: bool = Field(
        default=True,
        description="Enable debug mode.",
    )

    api_v1_prefix: str = Field(
        default="/api/v1",
        description="API version prefix.",
    )

    host: str = Field(
        default="0.0.0.0",
        description="Application host.",
    )

    port: int = Field(
        default=8000,
        description="Application port.",
    )

    #
    # -------------------------------------------------------------------------
    # Security
    # -------------------------------------------------------------------------
    #

    secret_key: str = Field(
        default="change-me",
        description="JWT signing secret.",
    )

    algorithm: str = Field(
        default="HS256",
        description="JWT signing algorithm.",
    )

    access_token_expire_minutes: int = Field(
        default=30,
    )

    refresh_token_expire_days: int = Field(
        default=7,
    )

    #
    # -------------------------------------------------------------------------
    # PostgreSQL
    # -------------------------------------------------------------------------
    #

    postgres_host: str = "localhost"
    postgres_port: int = 5432
    postgres_db: str = "enterprise_ai"
    postgres_user: str = "postgres"
    postgres_password: str = "postgres"

    #
    # -------------------------------------------------------------------------
    # Redis
    # -------------------------------------------------------------------------
    #

    redis_host: str = "localhost"
    redis_port: int = 6379

    #
    # -------------------------------------------------------------------------
    # Kafka
    # -------------------------------------------------------------------------
    #

    kafka_bootstrap_servers: str = "localhost:9092"

    #
    # -------------------------------------------------------------------------
    # Qdrant
    # -------------------------------------------------------------------------
    #

    qdrant_url: str = "http://localhost:6333"

    #
    # -------------------------------------------------------------------------
    # Logging
    # -------------------------------------------------------------------------
    #

    log_level: str = "INFO"

    sqlalchemy_echo: bool = False

    #
    # -------------------------------------------------------------------------
    # OpenTelemetry
    # -------------------------------------------------------------------------
    #

    otel_exporter_otlp_endpoint: str = "http://localhost:4318"

    #
    # -------------------------------------------------------------------------
    # LLM
    # -------------------------------------------------------------------------
    #

    openai_api_key: str = ""

    @computed_field
    @property
    def database_url(self) -> str:
        """
        Build the PostgreSQL connection URL.

        Returns:
            SQLAlchemy-compatible PostgreSQL connection string.
        """
        return (
            f"postgresql+psycopg://"
            f"{self.postgres_user}:{self.postgres_password}"
            f"@{self.postgres_host}:{self.postgres_port}"
            f"/{self.postgres_db}"
        )


@lru_cache
def get_settings() -> Settings:
    """
    Return a cached Settings instance.

    Using a cached singleton avoids repeatedly reading environment variables
    during application execution.

    Returns:
        Application settings.
    """
    return Settings()


settings = get_settings()
