from functools import lru_cache
from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

PROJECT_ROOT = Path(__file__).resolve().parents[2]


class Settings(BaseSettings):
    """Application configuration, sourced from environment variables."""

    model_config = SettingsConfigDict(env_file=str(PROJECT_ROOT / ".env"), extra="ignore")

    app_name: str = "KTU Mate"
    app_tagline: str = "Your semester. Your study companion."
    restrict_legacy_content: bool = False
    app_env: str = "development"  # development | test | production
    debug: bool = False
    api_prefix: str = "/api"
    frontend_url: str = "http://localhost:3000"
    backend_url: str = "http://localhost:8000"

    database_url: str = "postgresql+psycopg://supplyprep:supplyprep@localhost:5433/supplyprep"
    redis_url: str = "redis://localhost:6379/0"

    # Session
    session_secret: str = "change-me-in-production"
    session_cookie_name: str = "supplyprep_session"
    session_max_age_seconds: int = 60 * 60 * 24 * 30

    # Google OAuth
    google_client_id: str = ""
    google_client_secret: str = ""
    google_redirect_uri: str = "http://localhost:8000/api/auth/google/callback"

    # Development-only email sign-in. Never enabled in production.
    dev_auth_enabled: bool = False

    # NOTE: there is deliberately no AI provider configuration here. Answer
    # generation is an offline content-preparation activity; the running
    # application only reads pre-generated answers from the database.

    data_dir: Path = PROJECT_ROOT / "data"
    admin_emails: str = ""

    @property
    def display_name(self) -> str:
        if self.app_name in {"KTU Vault", "KTU SupplyPrep"}:
            return "KTU Mate"
        return self.app_name

    @property
    def is_production(self) -> bool:
        return self.app_env == "production"

    @property
    def admin_email_list(self) -> list[str]:
        return [e.strip().lower() for e in self.admin_emails.split(",") if e.strip()]


@lru_cache
def get_settings() -> Settings:
    return Settings()
