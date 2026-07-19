"""Application configuration using Pydantic Settings."""

from functools import lru_cache
from typing import Literal

from pydantic import Field, PostgresDsn, computed_field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    # Application
    app_name: str = "ShelfEye"
    app_env: Literal["development", "staging", "production"] = "development"
    debug: bool = False
    log_level: str = "INFO"
    secret_key: str = Field(default="dev-secret-key-change-me-in-production-32chars", min_length=32)
    api_v1_prefix: str = "/api/v1"

    # Database
    postgres_host: str = "localhost"
    postgres_port: int = 5432
    postgres_user: str = "shelfeye"
    postgres_password: str = "shelfeye_dev_password"
    postgres_db: str = "shelfeye"
    database_url: PostgresDsn | None = None

    @computed_field  # type: ignore[prop-decorator]
    @property
    def async_database_url(self) -> str:
        if self.database_url:
            return str(self.database_url)
        return (
            f"postgresql+asyncpg://{self.postgres_user}:{self.postgres_password}"
            f"@{self.postgres_host}:{self.postgres_port}/{self.postgres_db}"
        )

    # JWT
    jwt_secret_key: str = Field(default="dev-jwt-secret-key-change-me-in-production-32c", min_length=32)
    jwt_algorithm: str = "HS256"
    jwt_access_token_expire_minutes: int = 30
    jwt_refresh_token_expire_days: int = 7

    # S3 / MinIO
    s3_endpoint_url: str | None = "http://localhost:9000"
    s3_access_key: str = "minioadmin"
    s3_secret_key: str = "minioadmin"
    s3_bucket_name: str = "shelfeye-documents"
    s3_region: str = "us-east-1"
    s3_use_ssl: bool = False

    # Vector store
    vector_store_type: Literal["faiss", "opensearch"] = "faiss"
    faiss_index_path: str = "./data/faiss_index"
    opensearch_host: str = "localhost"
    opensearch_port: int = 9200

    # AWS / Bedrock
    aws_region: str = "us-east-1"
    aws_access_key_id: str | None = None
    aws_secret_access_key: str | None = None
    bedrock_embedding_model: str = "amazon.titan-embed-text-v2:0"
    bedrock_llm_model: str = "anthropic.claude-3-5-sonnet-20241022-v2:0"

    # Feature flags
    feature_ai_copilot: bool = True
    feature_rag: bool = True
    feature_deterministic_scoring: bool = True

    # Multi-tenancy
    default_tenant_id: str = "00000000-0000-0000-0000-000000000001"
    enable_rls: bool = True

    @property
    def is_development(self) -> bool:
        return self.app_env == "development"


@lru_cache
def get_settings() -> Settings:
    return Settings()
