from playwright.sync_api import Page, expect


class InventoryPage:
    """Product list, opens right after login."""

    def __init__(self, page: Page):
        self.page = page
        self.items = page.get_by_test_id("inventory-item")
        self.names = page.get_by_test_id("inventory-item-name")
        self.prices = page.get_by_test_id("inventory-item-price")
        self.images = page.locator("img.inventory_item_img")
        self.add_buttons = page.get_by_role("button", name="Add to cart")
        self.sort = page.get_by_test_id("product-sort-container")
        self.cart_link = page.get_by_test_id("shopping-cart-link")
        self.cart_badge = page.get_by_test_id("shopping-cart-badge")
        self.menu_button = page.get_by_role("button", name="Open Menu")
        self.logout_link = page.get_by_test_id("logout-sidebar-link")

    def should_be_opened(self):
        expect(self.page).to_have_url("/inventory.html")
        expect(self.items).not_to_have_count(0)

    def _card(self, product: str):
        return self.items.filter(has=self.page.get_by_text(product, exact=True))

    def add_to_cart(self, product: str):
        self._card(product).get_by_role("button", name="Add to cart").click()

    def remove_from_cart(self, product: str):
        self._card(product).get_by_role("button", name="Remove").click()

    def get_price(self, product: str) -> str:
        return self._card(product).get_by_test_id("inventory-item-price").inner_text()

    def open_product(self, product: str):
        self._card(product).get_by_test_id("inventory-item-name").click()

    def sort_by(self, option: str):
        self.sort.select_option(label=option)

    def get_prices(self) -> list[float]:
        return [float(price.replace("$", "")) for price in self.prices.all_inner_texts()]

    def get_names(self) -> list[str]:
        return self.names.all_inner_texts()

    def get_image_links(self) -> list[str]:
        return [image.get_attribute("src") for image in self.images.all()]

    def open_cart(self):
        self.cart_link.click()

    def logout(self):
        self.menu_button.click()
        self.logout_link.click()
