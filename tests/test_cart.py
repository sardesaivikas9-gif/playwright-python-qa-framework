from playwright.sync_api import expect
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage

def test_add_item_to_cart(login_page: LoginPage, inventory_page: InventoryPage):
    # 1. Log in using LoginPage
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    # 2. Verify we landed on Products page and add item
    expect(inventory_page.page_title).to_have_text("Products")
    inventory_page.add_backpack_to_cart()

    # 3. Verify the cart counter badge shows "1"
    expect(inventory_page.cart_badge).to_have_text("1")
