"""Pytest fixtures, CLI options, and failure screenshot hooks."""

from __future__ import annotations

from datetime import datetime
from pathlib import Path
import pytest
from selenium.common.exceptions import WebDriverException
from selenium.webdriver.remote.webdriver import WebDriver

from config.config_reader import ConfigReader, PROJECT_ROOT
from utilities.driver_factory import DriverFactory


def pytest_addoption(parser: pytest.Parser) -> None:
    """Register optional CLI overrides for browser and headless execution."""
    parser.addoption(
        "--browser",
        action="store",
        default=None,
        help="Override BROWSER from .env ('chrome' or 'edge').",
    )
    parser.addoption(
        "--headless",
        action="store",
        default=None,
        help="Override HEADLESS from .env ('true' or 'false').",
    )


def _resolve_headless(cli_value: str | None) -> bool:
    """Resolve headless setting from CLI option or .env."""
    if cli_value is None:
        return ConfigReader.is_headless()
    normalized = cli_value.strip().lower()
    if normalized in {"true", "1", "yes"}:
        return True
    if normalized in {"false", "0", "no"}:
        return False
    raise ValueError(f"--headless must be 'true' or 'false', got '{cli_value}'.")


@pytest.fixture(scope="function")
def driver(request: pytest.FixtureRequest) -> WebDriver:
    """Provide a fresh WebDriver instance per test and quit cleanly on teardown."""
    cli_browser = request.config.getoption("--browser")
    cli_headless = request.config.getoption("--headless")

    browser_name = cli_browser.strip().lower() if cli_browser else ConfigReader.get_browser()
    headless = _resolve_headless(cli_headless)

    web_driver = DriverFactory.create_driver(browser_name, headless=headless)
    yield web_driver
    web_driver.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item: pytest.Item, call: pytest.CallInfo):
    """Capture a screenshot in reports/screenshots when a test fails."""
    outcome = yield
    report = outcome.get_result()
    if report.when != "call" or not report.failed:
        return

    web_driver = item.funcargs.get("driver")
    if web_driver is None:
        return

    screenshots_dir = Path(PROJECT_ROOT) / "reports" / "screenshots"
    screenshots_dir.mkdir(parents=True, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    screenshot_path = screenshots_dir / f"{item.name}_{timestamp}.png"
    try:
        web_driver.save_screenshot(str(screenshot_path))
    except WebDriverException:
        # Ignore screenshot failures (e.g., if an unexpected modal alert is open).
        pass
