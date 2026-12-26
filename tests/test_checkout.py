import allure
import pytest
from playwright.sync_api import expect

pytestmark = allure.feature("Checkout")

BACKPACK = "Sauce Labs Backpack"
BIKE_LIGHT = "Sauce Labs Bike Light"


@pytest.mark.smoke
@allure.title("TC-09 User buys a product")
def test_user_can_buy_product(inventory_page, cart_page, checkout_page):
    inventory_page.add_to_cart(BACKPACK)
    inventory_page.open_cart()
    cart_page.checkout()
    checkout_page.fill_customer("Test", "User", "050000")
    checkout_page.go_to_overview()
    checkout_page.finish()

    expect(checkout_page.complete_header).to_have_text("Thank you for your order!")
    expect(inventory_page.cart_badge).to_have_count(0)


@allure.title("TC-10 Order total = products + tax")
def test_order_total_is_correct(inventory_page, cart_page, checkout_page):
    inventory_page.add_to_cart(BACKPACK)
    inventory_page.add_to_cart(BIKE_LIGHT)
    inventory_page.open_cart()
    cart_page.checkout()
    checkout_page.fill_customer("Test", "User", "050000")
    checkout_page.go_to_overview()
    expect(checkout_page.total).to_be_visible()

    prices = [checkout_page.money(price) for price in checkout_page.prices.all_inner_texts()]
    subtotal = checkout_page.money(checkout_page.subtotal.inner_text())
    tax = checkout_page.money(checkout_page.tax.inner_text())
    total = checkout_page.money(checkout_page.total.inner_text())

    # Money is float here, so compare with a small tolerance.
    assert subtotal == pytest.approx(sum(prices), abs=0.001)
    assert total == pytest.approx(subtotal + tax, abs=0.001)


@pytest.mark.negative
@allure.title("TC-11 Checkout needs customer data: {error}")
@pytest.mark.parametrize(
    "first_name, last_name, postal_code, error",
    [
        ("", "User", "050000", "First Name is required"),
        ("Test", "", "050000", "Last Name is required"),
        ("Test", "User", "", "Postal Code is required"),
    ],
    ids=["no-first-name", "no-last-name", "no-postal-code"],
)
def test_checkout_requires_customer_data(
    inventory_page, cart_page, checkout_page, first_name, last_name, postal_code, error
):
    inventory_page.add_to_cart(BACKPACK)
    inventory_page.open_cart()
    cart_page.checkout()

    checkout_page.fill_customer(first_name, last_name, postal_code)
    checkout_page.go_to_overview()

    expect(checkout_page.error).to_contain_text(error)
