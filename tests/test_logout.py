from playwright.sync_api import Page, expect

from pages.login_page import LoginPage


def test_logout(page: Page, login_page: LoginPage):
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")
    expect(page.locator(".title")).to_have_text("Products")

    page.get_by_role("button", name="Open Menu").click()
    page.locator("#logout_sidebar_link").click()

    expect(page).to_have_url("https://www.saucedemo.com/")
    expect(login_page.login_button).to_be_visible()
