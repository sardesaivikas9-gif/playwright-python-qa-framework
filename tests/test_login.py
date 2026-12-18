import re
import pytest
from playwright.sync_api import Page, expect
from pages.login_page import LoginPage

def test_valid_login(page: Page, login_page: LoginPage):
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    expect(page).to_have_url(re.compile("inventory"))
    expect(page.locator(".title")).to_have_text("Products")

@pytest.mark.parametrize("username, password, expected_error", [
    ("locked_out_user", "secret_sauce", "Sorry, this user has been locked out"),
    ("standard_user", "wrong_pass", "Username and password do not match"),
    ("", "secret_sauce", "Username is required"),
])
def test_invalid_login(login_page: LoginPage, username: str, password: str, expected_error: str):
    login_page.open()
    login_page.login(username, password)

    expect(login_page.error_message).to_contain_text(expected_error)
