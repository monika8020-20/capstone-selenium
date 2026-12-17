"""Page Object representing the Guru99 Bank Login Page."""

from __future__ import annotations

from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver

from config.config_reader import ConfigReader
from pages.base_page import BasePage
from pages.home_page import HomePage


class LoginPage(BasePage):
    """Encapsulates locators and interactions for the Guru99 Bank Login Page."""

    USER_ID_LABEL = (By.XPATH, "//td[normalize-space()='UserID']")
    PASSWORD_LABEL = (By.XPATH, "//td[normalize-space()='Password']")
    USER_ID_INPUT = (By.NAME, "uid")
    PASSWORD_INPUT = (By.NAME, "password")
    LOGIN_BUTTON = (By.NAME, "btnLogin")
    RESET_BUTTON = (By.NAME, "btnReset")

    def __init__(self, driver: WebDriver, explicit_wait: int | None = None) -> None:
        timeout = (
            explicit_wait
            if explicit_wait is not None
            else ConfigReader.get_explicit_wait()
        )
        super().__init__(driver, timeout)

    def load(self) -> LoginPage:
        """Navigate to the application URL configured in .env and wait for form load."""
        self.open_url(ConfigReader.get_base_url())
        self.wait_for_element_visible(self.USER_ID_INPUT)
        return self

    def is_user_id_field_present(self) -> bool:
        """Check that the UserID label and text input field are displayed."""
        return self.is_element_displayed(self.USER_ID_LABEL) and self.is_element_displayed(
            self.USER_ID_INPUT
        )

    def is_password_field_present(self) -> bool:
        """Check that the Password label and text input field are displayed."""
        return self.is_element_displayed(self.PASSWORD_LABEL) and self.is_element_displayed(
            self.PASSWORD_INPUT
        )

    def is_login_button_present(self) -> bool:
        """Check that the LOGIN button is displayed."""
        return self.is_element_displayed(self.LOGIN_BUTTON)

    def is_reset_button_present(self) -> bool:
        """Check that the RESET button is displayed."""
        return self.is_element_displayed(self.RESET_BUTTON)

    def get_login_button_text(self) -> str:
        """Return the value/label of the LOGIN button."""
        return self.get_attribute(self.LOGIN_BUTTON, "value").strip()

    def get_reset_button_text(self) -> str:
        """Return the value/label of the RESET button."""
        return self.get_attribute(self.RESET_BUTTON, "value").strip()

    def enter_user_id(self, user_id: str) -> None:
        """Populate the UserID input field."""
        self.enter_text(self.USER_ID_INPUT, user_id)

    def enter_password(self, password: str) -> None:
        """Populate the Password input field."""
        self.enter_text(self.PASSWORD_INPUT, password)

    def get_entered_user_id(self) -> str:
        """Return the value currently populated in the UserID input field."""
        return self.get_attribute(self.USER_ID_INPUT, "value")

    def get_entered_password(self) -> str:
        """Return the value currently populated in the Password input field."""
        return self.get_attribute(self.PASSWORD_INPUT, "value")

    def click_login(self) -> HomePage:
        """Click the LOGIN button and return the HomePage object."""
        self.click(self.LOGIN_BUTTON)
        return HomePage(self.driver, self.explicit_wait)

    def login(self, user_id: str, password: str) -> HomePage:
        """Enter credentials, submit the login form, and return the HomePage object."""
        self.enter_user_id(user_id)
        self.enter_password(password)
        return self.click_login()
