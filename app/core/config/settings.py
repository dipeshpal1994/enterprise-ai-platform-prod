"""
Application configuration.

This module provides the central configuration for the Enterprise AI Platform.
Settings are loaded from environment variables through Pydantic Settings and
should be imported from `app.core.config` instead of reading environment
variables directly.
"""

from functools import lru_cache
from typing import Literal

from pydantic import Field, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

Environment = Literal["development", "test", "staging", "production"]
LogLevel = Literal["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"]
LLMProvider = Literal["local", "openai"]


class Settings(BaseSettings):
    """Typed runtime settings loaded from environment variables."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    app_name: str = Field(default="Enterprise AI Platform", description="Application name.")
    app_env: Environment = Field(default="development", description="Current environment.")
    debug: bool = Field(default=True, description="Enable debug mode.")
    api_v1_prefix: str = Field(default="/api/v1", description="Versioned API prefix.")
    host: str = Field(default="0.0.0.0", description="Application host.")
    port: int = Field(default=8000, ge=1, le=65535, description="Application port.")

    secret_key: str = Field(default="change-me", min_length=8, description="JWT signing secret.")
    algorithm: str = Field(default="HS256", description="JWT signing algorithm.")
    access_token_expire_minutes: int = Field(default=30, ge=1, le=1440)
    refresh_token_expire_days: int = Field(default=7, ge=1, le=90)

    postgres_host: str = "localhost"
    postgres_port: int = Field(default=5432, ge=1, le=65535)
    postgres_db: str = "enterprise_ai"
    postgres_user: str = "postgres"
    postgres_password: str = "postgres"
    sqlalchemy_echo: bool = False
    db_pool_size: int = Field(default=10, ge=1, le=100)
    db_max_overflow: int = Field(default=20, ge=0, le=200)
    db_pool_recycle_seconds: int = Field(default=3600, ge=60, le=86400)
    db_pool_pre_ping: bool = True
    db_statement_timeout_ms: int = Field(default=30000, ge=1000, le=300000)

    redis_host: str = "localhost"
    redis_port: int = Field(default=6379, ge=1, le=65535)
    redis_db: int = Field(default=0, ge=0, le=15)
    redis_url: str | None = None
    redis_enabled: bool = False

    kafka_bootstrap_servers: str = "localhost:9092"
    kafka_enabled: bool = False

    qdrant_url: str = "http://localhost:6333"
    qdrant_collection: str = "enterprise_ai_documents"
    qdrant_enabled: bool = False
    vector_dimensions: int = Field(default=64, ge=1, le=4096)

    log_level: LogLevel = "INFO"
    log_json: bool = False

    otel_exporter_otlp_endpoint: str = "http://localhost:4318"
    otel_enabled: bool = False

    openai_api_key: str = ""
    llm_provider: LLMProvider = "local"
    llm_model: str = "gpt-4o-mini"

    @field_validator("api_v1_prefix")
    @classmethod
    def validate_api_prefix(cls, value: str) -> str:
        """Ensure the API prefix is absolute and does not end with a slash."""
        if not value.startswith("/"):
            raise ValueError("API_V1_PREFIX must start with '/'.")
        return value.rstrip("/") or "/"

    @field_validator("algorithm")
    @classmethod
    def validate_jwt_algorithm(cls, value: str) -> str:
        """Allow only supported JWT algorithms."""
        allowed = {"HS256", "HS384", "HS512"}
        if value not in allowed:
            raise ValueError(f"ALGORITHM must be one of {sorted(allowed)}.")
        return value

    @property
    def database_url(self) -> str:
        """Return the SQLAlchemy-compatible PostgreSQL connection URL."""
        return (
            f"postgresql+psycopg://"
            f"{self.postgres_user}:{self.postgres_password}"
            f"@{self.postgres_host}:{self.postgres_port}"
            f"/{self.postgres_db}"
        )

    @property
    def effective_redis_url(self) -> str:
        """Return the configured Redis connection URL."""
        if self.redis_url:
            return self.redis_url
        return f"redis://{self.redis_host}:{self.redis_port}/{self.redis_db}"

    @property
    def is_production(self) -> bool:
        """Return whether the current environment is production."""
        return self.app_env == "production"

    def validate_production_ready(self) -> None:
        """Fail fast for unsafe settings when running in production."""
        if not self.is_production:
            return

        failures: list[str] = []
        if self.debug:
            failures.append("DEBUG must be false in production.")
        if self.secret_key == "change-me" or len(self.secret_key) < 32:
            failures.append("SECRET_KEY must be replaced with a strong production secret.")
        if self.postgres_password == "postgres":
            failures.append("POSTGRES_PASSWORD must be replaced for production.")
        if self.llm_provider == "openai" and not self.openai_api_key:
            failures.append("OPENAI_API_KEY is required when LLM_PROVIDER=openai.")

        if failures:
            raise RuntimeError("Production configuration is unsafe: " + " ".join(failures))


@lru_cache
def get_settings() -> Settings:
    """Return the cached application settings instance."""
    return Settings()


settings = get_settings()
