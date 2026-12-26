import allure
from playwright.sync_api import expect

pytestmark = allure.feature("Cart")

BACKPACK = "Sauce Labs Backpack"
BIKE_LIGHT = "Sauce Labs Bike Light"


@allure.title("TC-06 Added products are in the cart")
def test_added_products_are_in_cart(inventory_page, cart_page):
    inventory_page.add_to_cart(BACKPACK)
    inventory_page.add_to_cart(BIKE_LIGHT)
    expect(inventory_page.cart_badge).to_have_text("2")

    inventory_page.open_cart()

    expect(cart_page.names).to_have_text([BACKPACK, BIKE_LIGHT])


@allure.title("TC-07 Removing the only product clears the cart badge")
def test_remove_product_clears_badge(inventory_page):
    inventory_page.add_to_cart(BACKPACK)
    expect(inventory_page.cart_badge).to_have_text("1")

    inventory_page.remove_from_cart(BACKPACK)

    expect(inventory_page.cart_badge).to_have_count(0)


@allure.title("TC-08 Cart survives a page reload")
def test_cart_survives_reload(page, inventory_page):
    inventory_page.add_to_cart(BACKPACK)

    page.reload()

    expect(inventory_page.cart_badge).to_have_text("1")
