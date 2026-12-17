"""WebDriver factory supporting Google Chrome and Microsoft Edge."""

from __future__ import annotations

from typing import Type
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.edge.options import Options as EdgeOptions
from selenium.webdriver.remote.webdriver import WebDriver


class DriverFactory:
    """Creates configured Selenium WebDriver instances for supported browsers."""

    _BROWSER_REGISTRY: dict[str, tuple[Type[ChromeOptions | EdgeOptions], Type[WebDriver], tuple[str, ...]]] = {
        "chrome": (ChromeOptions, webdriver.Chrome, ("--disable-gpu", "--no-sandbox")),
        "edge": (EdgeOptions, webdriver.Edge, ("--disable-gpu",)),
    }

    @classmethod
    def create_driver(cls, browser_name: str, headless: bool = False) -> WebDriver:
        """Instantiate and return a WebDriver for 'chrome' or 'edge'."""
        normalized = browser_name.strip().lower()
        entry = cls._BROWSER_REGISTRY.get(normalized)
        if entry is None:
            supported = ", ".join(sorted(cls._BROWSER_REGISTRY))
            raise ValueError(
                f"Unsupported browser '{browser_name}'. Supported browsers: {supported}."
            )

        options_cls, driver_cls, extra_args = entry
        options = options_cls()
        if headless:
            options.add_argument("--headless=new")
            options.add_argument("--window-size=1920,1080")
        for arg in extra_args:
            options.add_argument(arg)

        driver = driver_cls(options=options)
        if not headless:
            driver.maximize_window()
        return driver
