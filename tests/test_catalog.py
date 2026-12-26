import allure
import pytest
from playwright.sync_api import expect

from pages.product_page import ProductPage

pytestmark = allure.feature("Catalog")


@allure.title("TC-04 Sorting by price: {option}")
@pytest.mark.parametrize(
    "option, descending",
    [("Price (low to high)", False), ("Price (high to low)", True)],
    ids=["low-to-high", "high-to-low"],
)
def test_sort_by_price(inventory_page, option, descending):
    prices_before = inventory_page.get_prices()

    inventory_page.sort_by(option)

    assert inventory_page.get_prices() == sorted(prices_before, reverse=descending)


@allure.title("TC-05 Sorting by name: Z to A and back")
def test_sort_by_name(inventory_page):
    names_before = inventory_page.get_names()

    inventory_page.sort_by("Name (Z to A)")
    assert inventory_page.get_names() == sorted(names_before, reverse=True)

    # A to Z is the default order, so it is checked after another one.
    inventory_page.sort_by("Name (A to Z)")
    assert inventory_page.get_names() == sorted(names_before)


@allure.title("TC-12 Every product has a name, its own picture, a price and a button")
def test_product_cards_are_complete(inventory_page):
    count = inventory_page.items.count()

    assert all(name.strip() for name in inventory_page.get_names())
    assert all(price > 0 for price in inventory_page.get_prices())
    assert len(set(inventory_page.get_image_links())) == count
    expect(inventory_page.add_buttons).to_have_count(count)


@allure.title("TC-13 Product page shows the same name and price as the list")
def test_product_page_matches_list(page, inventory_page):
    product = "Sauce Labs Backpack"
    price_in_list = inventory_page.get_price(product)

    inventory_page.open_product(product)

    product_page = ProductPage(page)
    expect(product_page.name).to_have_text(product)
    expect(product_page.price).to_have_text(price_in_list)
