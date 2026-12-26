from playwright.sync_api import Page


class CheckoutPage:
    """Checkout: customer data, order overview, final screen."""

    def __init__(self, page: Page):
        self.page = page
        self.first_name = page.get_by_test_id("firstName")
        self.last_name = page.get_by_test_id("lastName")
        self.postal_code = page.get_by_test_id("postalCode")
        self.continue_button = page.get_by_test_id("continue")
        self.finish_button = page.get_by_test_id("finish")
        self.error = page.get_by_test_id("error")
        self.prices = page.get_by_test_id("inventory-item-price")
        self.subtotal = page.get_by_test_id("subtotal-label")
        self.tax = page.get_by_test_id("tax-label")
        self.total = page.get_by_test_id("total-label")
        self.complete_header = page.get_by_test_id("complete-header")

    def fill_customer(self, first_name: str, last_name: str, postal_code: str):
        self.first_name.fill(first_name)
        self.last_name.fill(last_name)
        self.postal_code.fill(postal_code)

    def go_to_overview(self):
        self.continue_button.click()

    def finish(self):
        self.finish_button.click()

    @staticmethod
    def money(text: str) -> float:
        """'Total: $43.18' -> 43.18"""
        return float(text.split("$")[1])
