"""Base Page Object containing shared Selenium WebDriver and wait helpers."""

from __future__ import annotations

from selenium.common.exceptions import TimeoutException
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


Locator = tuple[str, str]


class BasePage:
    """Base class inherited by all Page Objects in the framework."""

    def __init__(self, driver: WebDriver, explicit_wait: int) -> None:
        self.driver = driver
        self.explicit_wait = explicit_wait
        self.wait = WebDriverWait(driver, explicit_wait)

    def open_url(self, url: str) -> None:
        """Navigate the browser to the specified URL."""
        self.driver.get(url)

    def get_title(self) -> str:
        """Return the current page title."""
        return self.driver.title

    def get_current_url(self) -> str:
        """Return the current browser URL."""
        return self.driver.current_url

    def wait_for_element_visible(self, locator: Locator) -> WebElement:
        """Wait until the element located by `locator` is visible and return it."""
        return self.wait.until(EC.visibility_of_element_located(locator))

    def wait_for_element_clickable(self, locator: Locator) -> WebElement:
        """Wait until the element located by `locator` is clickable and return it."""
        return self.wait.until(EC.element_to_be_clickable(locator))

    def is_element_displayed(self, locator: Locator) -> bool:
        """Return True if the element is visible within the wait timeout, else False."""
        try:
            return self.wait_for_element_visible(locator).is_displayed()
        except TimeoutException:
            return False

    def enter_text(self, locator: Locator, text: str) -> None:
        """Clear an input element and enter the given text."""
        element = self.wait_for_element_visible(locator)
        element.clear()
        element.send_keys(text)

    def click(self, locator: Locator) -> None:
        """Scroll an element into view and click it once clickable."""
        element = self.wait_for_element_clickable(locator)
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});", element
        )
        element.click()

    def get_attribute(self, locator: Locator, attribute_name: str) -> str:
        """Return the requested attribute value for a visible element."""
        element = self.wait_for_element_visible(locator)
        value = element.get_attribute(attribute_name)
        return "" if value is None else value

    def wait_for_title_is(self, expected_title: str) -> bool:
        """Wait until the page title matches `expected_title`."""
        return self.wait.until(EC.title_is(expected_title))

    def wait_for_url_to_change(self, previous_url: str) -> bool:
        """Wait until the current URL differs from `previous_url`."""
        return self.wait.until(EC.url_changes(previous_url))
