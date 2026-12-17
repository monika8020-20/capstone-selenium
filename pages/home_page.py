"""Page Object representing the Guru99 Bank Manager Home Page."""

from __future__ import annotations

from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver

from config.config_reader import ConfigReader
from pages.base_page import BasePage


class HomePage(BasePage):
    """Encapsulates locators and interactions for the Guru99 Bank Manager Home Page."""

    MANAGER_LINK = (By.LINK_TEXT, "Manager")
    NEW_CUSTOMER_LINK = (By.LINK_TEXT, "New Customer")

    def __init__(self, driver: WebDriver, explicit_wait: int | None = None) -> None:
        timeout = (
            explicit_wait
            if explicit_wait is not None
            else ConfigReader.get_explicit_wait()
        )
        super().__init__(driver, timeout)

    def wait_until_loaded(self, expected_title: str) -> None:
        """Wait until screen traversal completes and the Manager Home Page is loaded."""
        self.wait_for_title_is(expected_title)
        self.wait_for_element_visible(self.MANAGER_LINK)

    def is_manager_link_present(self) -> bool:
        """Return True if the 'Manager' navigation hyperlink is visible."""
        return self.is_element_displayed(self.MANAGER_LINK)

    def is_new_customer_link_present(self) -> bool:
        """Return True if the 'New Customer' navigation hyperlink is visible."""
        return self.is_element_displayed(self.NEW_CUSTOMER_LINK)
