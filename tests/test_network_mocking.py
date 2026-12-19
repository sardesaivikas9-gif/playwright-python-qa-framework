import re
from playwright.sync_api import Page, expect
from pages.login_page import LoginPage


def test_block_images_for_fast_execution(page: Page, login_page: LoginPage):
    # Intercept all image requests and abort them to simulate bandwidth optimization
    page.route(re.compile(r"\.(png|jpg|jpeg|svg)$"),
               lambda route: route.abort())

    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    # Verify page still loads and functions cleanly even when image assets are blocked
    expect(page.locator(".title")).to_have_text("Products")


def test_simulate_api_server_error(page: Page):
    # Intercept a backend API call and force a simulated HTTP 500 Server Error
    page.route("**/users/1", lambda route: route.fulfill(
        status=500,
        content_type="application/json",
        body='{"error": "Internal Server Error"}'
    ))

    # Build URL cleanly without auto-formatting glitches
    target_url = "".join(["https://", "jsonplaceholder",
                         ".typicode", ".com/users/1"])
    response = page.goto(target_url)
    assert response.status == 500
    assert "Internal Server Error" in response.text()
