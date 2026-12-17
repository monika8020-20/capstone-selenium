"""Environment configuration reader backed by python-dotenv."""

from __future__ import annotations

import os
from pathlib import Path
from dotenv import load_dotenv

PROJECT_ROOT = Path(__file__).resolve().parent.parent
ENV_FILE = PROJECT_ROOT / ".env"

load_dotenv(dotenv_path=ENV_FILE, override=False)


class ConfigReader:
    """Provides typed access to configuration values defined in the .env file."""

    @staticmethod
    def _get_required_env(key: str) -> str:
        """Return a non-empty environment variable or raise a clear ValueError."""
        value = os.getenv(key)
        if value is None or not value.strip():
            raise ValueError(
                f"Missing required environment variable '{key}'. "
                f"Ensure it is set in '{ENV_FILE}'."
            )
        return value.strip()

    @classmethod
    def get_base_url(cls) -> str:
        """Return the application base URL from .env."""
        return cls._get_required_env("BASE_URL")

    @classmethod
    def get_browser(cls) -> str:
        """Return the configured browser name (chrome or edge) from .env."""
        return cls._get_required_env("BROWSER").lower()

    @classmethod
    def get_login_page_title(cls) -> str:
        """Return the expected login page title from .env."""
        return cls._get_required_env("LOGIN_PAGE_TITLE")

    @classmethod
    def get_home_page_title(cls) -> str:
        """Return the expected home page title from .env."""
        return cls._get_required_env("HOME_PAGE_TITLE")

    @classmethod
    def get_test_data_path(cls) -> Path:
        """Return the resolved path to the Excel test data file from .env."""
        configured_path = Path(cls._get_required_env("TEST_DATA_PATH"))
        if configured_path.is_absolute():
            return configured_path
        return PROJECT_ROOT / configured_path

    @classmethod
    def get_explicit_wait(cls) -> int:
        """Return the explicit wait timeout in seconds from .env."""
        raw_value = cls._get_required_env("EXPLICIT_WAIT")
        try:
            wait_seconds = int(raw_value)
        except ValueError as exc:
            raise ValueError(
                f"EXPLICIT_WAIT must be an integer, got '{raw_value}'."
            ) from exc
        if wait_seconds <= 0:
            raise ValueError("EXPLICIT_WAIT must be greater than zero.")
        return wait_seconds

    @classmethod
    def is_headless(cls) -> bool:
        """Return whether browsers should run in headless mode from .env."""
        raw_value = cls._get_required_env("HEADLESS").lower()
        if raw_value in {"true", "1", "yes"}:
            return True
        if raw_value in {"false", "0", "no"}:
            return False
        raise ValueError(
            f"HEADLESS must be 'true' or 'false', got '{raw_value}'."
        )
