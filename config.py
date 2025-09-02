import os
import logging
from dataclasses import dataclass
from functools import lru_cache

from dotenv import load_dotenv


@dataclass(frozen=True)
class Settings:
    ENV: str
    DEBUG: bool
    SECRET_KEY: str
    HOST: str
    PORT: int
    LOG_LEVEL: str


@lru_cache(maxsize=1)
def get_settings() -> "Settings":
    """Load .env and return a Settings instance."""
    load_dotenv()

    env_name = os.getenv("ENV") or os.getenv("FLASK_ENV") or "development"
    debug_val = (os.getenv("DEBUG") or "").strip().lower()
    debug = debug_val in {"1", "true", "t", "yes", "y", "on"} or env_name == "development"
    secret = os.getenv("SECRET_KEY", "dev-secret-change-me")
    host = os.getenv("HOST", "0.0.0.0")

    try:
        port = int(os.getenv("PORT", "5000"))
    except (TypeError, ValueError):
        port = 5000

    log_level = (os.getenv("LOG_LEVEL") or ("DEBUG" if debug else "INFO")).upper()

    return Settings(
        ENV=env_name,
        DEBUG=debug,
        SECRET_KEY=secret,
        HOST=host,
        PORT=port,
        LOG_LEVEL=log_level,
    )


def configure_logging(level_name: str | None = None) -> None:
    level = getattr(logging, (level_name or "INFO").upper(), logging.INFO)
    logging.basicConfig(
        level=level,
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    )
