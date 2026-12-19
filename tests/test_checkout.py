from playwright.sync_api import Page, expect

from pages.checkout_page import CheckoutPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


def test_complete_backpack_checkout(
    page: Page,
    login_page: LoginPage,
    inventory_page: InventoryPage,
    checkout_page: CheckoutPage,
):
    login_page.open()
    login_page.login("standard_user", "secret_sauce")
    expect(inventory_page.page_title).to_have_text("Products")

    inventory_page.add_backpack_to_cart()
    expect(inventory_page.cart_badge).to_have_text("1")

    checkout_page.open_cart()
    expect(page).to_have_url("https://www.saucedemo.com/cart.html")
    checkout_page.start_checkout()
    expect(page).to_have_url(
        "https://www.saucedemo.com/checkout-step-one.html")

    checkout_page.fill_information("Vikas", "Sardesai", "411014")
    checkout_page.continue_checkout()
    expect(page).to_have_url(
        "https://www.saucedemo.com/checkout-step-two.html")

    checkout_page.finish_order()
    expect(checkout_page.order_confirmation).to_have_text(
        "Thank you for your order!")
