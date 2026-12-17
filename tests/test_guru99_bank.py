"""Automated test suite (TC-1 to TC-5) for Guru99 Bank V4 using POM."""

from __future__ import annotations

from selenium.webdriver.remote.webdriver import WebDriver

from config.config_reader import ConfigReader
from pages.home_page import HomePage
from pages.login_page import LoginPage
from utilities.common_utils import CommonUtils


def _login_with_excel_credentials(driver: WebDriver) -> tuple[LoginPage, HomePage, str]:
    """Execute the common TC-3 login flow using credentials from TestData.xlsx.

    Returns:
        (login_page, home_page, pre_login_url)
    """
    login_page = LoginPage(driver).load()
    pre_login_url = login_page.get_current_url()

    user_id, password = CommonUtils.read_credentials_from_excel(
        ConfigReader.get_test_data_path()
    )

    login_page.enter_user_id(user_id)
    assert (
        login_page.get_entered_user_id() == user_id
    ), "User ID field was not populated with the value from TestData.xlsx."

    login_page.enter_password(password)
    assert (
        login_page.get_entered_password() == password
    ), "Password field was not populated with the value from TestData.xlsx."

    home_page = login_page.click_login()
    home_page.wait_for_url_to_change(pre_login_url)
    home_page.wait_until_loaded(ConfigReader.get_home_page_title())

    return login_page, home_page, pre_login_url


def test_tc01_validate_login_page_title(driver: WebDriver) -> None:
    """TC-1: Validate the title of the Guru99 Bank login page."""
    login_page = LoginPage(driver).load()
    expected_title = ConfigReader.get_login_page_title()
    actual_title = login_page.get_title()

    assert (
        actual_title == expected_title
    ), f"Expected login page title '{expected_title}', but got '{actual_title}'."


def test_tc02_validate_login_page_ui_elements(driver: WebDriver) -> None:
    """TC-2: Validate presence of LOGIN/RESET buttons and UserID/Password fields."""
    login_page = LoginPage(driver).load()

    assert login_page.is_user_id_field_present(), "UserID text field/label is not present."
    assert login_page.is_password_field_present(), "Password text field/label is not present."

    assert login_page.is_login_button_present(), "LOGIN button is not present."
    assert (
        login_page.get_login_button_text() == "LOGIN"
    ), f"Expected LOGIN button text 'LOGIN', got '{login_page.get_login_button_text()}'."

    assert login_page.is_reset_button_present(), "RESET button is not present."
    assert (
        login_page.get_reset_button_text() == "RESET"
    ), f"Expected RESET button text 'RESET', got '{login_page.get_reset_button_text()}'."


def test_tc03_validate_successful_login(driver: WebDriver) -> None:
    """TC-3: Validate login using Excel credentials and traversal to Home Screen."""
    _, home_page, pre_login_url = _login_with_excel_credentials(driver)

    post_login_url = home_page.get_current_url()
    assert (
        post_login_url != pre_login_url
    ), "URL did not change after clicking LOGIN; screen traversal did not occur."
    assert (
        home_page.is_manager_link_present()
    ), "Home Screen did not load expected 'Manager' element after login."


def test_tc04_validate_home_page_title(driver: WebDriver) -> None:
    """TC-4: Validate the title of the Home Screen after successful login."""
    _, home_page, _ = _login_with_excel_credentials(driver)

    expected_title = ConfigReader.get_home_page_title()
    actual_title = home_page.get_title()
    assert (
        actual_title == expected_title
    ), f"Expected home page title '{expected_title}', but got '{actual_title}'."


def test_tc05_validate_home_page_ui_elements(driver: WebDriver) -> None:
    """TC-5: Validate presence of 'Manager' and 'New Customer' hyperlinks on Home Screen."""
    _, home_page, _ = _login_with_excel_credentials(driver)

    assert (
        home_page.is_manager_link_present()
    ), "Hyperlink 'Manager' is not present on the Home Screen."
    assert (
        home_page.is_new_customer_link_present()
    ), "Hyperlink 'New Customer' is not present on the Home Screen."
