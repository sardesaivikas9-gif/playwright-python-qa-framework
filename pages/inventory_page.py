from playwright.sync_api import Page

class InventoryPage:
    def __init__(self, page: Page):
        self.page = page
        # Locators for the Products/Inventory screen
        self.page_title = page.locator(".title")
        self.backpack_add_btn = page.locator("[data-test='add-to-cart-sauce-labs-backpack']")
        self.cart_badge = page.locator("[data-test='shopping-cart-badge']")

    def add_backpack_to_cart(self):
        self.backpack_add_btn.click()
