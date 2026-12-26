from playwright.sync_api import Page


class ProductPage:
    """Page of one product."""

    def __init__(self, page: Page):
        self.page = page
        # data-test is the same here and in the product list, so while the page is opening
        # the test could still see the list. These classes exist only on the product page.
        self.name = page.locator(".inventory_details_name")
        self.price = page.locator(".inventory_details_price")
