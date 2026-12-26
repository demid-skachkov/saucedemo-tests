from playwright.sync_api import Page


class CartPage:
    """Products the user is about to buy."""

    def __init__(self, page: Page):
        self.page = page
        self.names = page.get_by_test_id("inventory-item-name")
        self.checkout_button = page.get_by_test_id("checkout")

    def checkout(self):
        self.checkout_button.click()
