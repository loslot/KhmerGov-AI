"""Application configuration loaded from environment variables."""

from functools import lru_cache
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Runtime settings for KhmerGov Copilot FastAPI backend."""

    app_name: str = "KhmerGov Copilot API"
    app_version: str = "1.0.0"
    database_url: str = "sqlite:///./khmergov.db"
    gemini_api_key: str = ""
    gemini_model: str = "gemini-2.5-flash"
    dataef_base_url: str = "https://data.mef.gov.kh/api/v1"
    dataef_locations_dataset_id: str = "pd_66a8603a00604c000123e147"
    default_exchange_rate_khr: float = 4050.0
    cors_origins: str = "http://localhost:3000,http://127.0.0.1:3000"
    request_timeout_seconds: float = 8.0

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    @property
    def cors_origin_list(self) -> list[str]:
        return [o.strip() for o in self.cors_origins.split(",") if o.strip()]


@lru_cache
def get_settings() -> Settings:
    return Settings()
