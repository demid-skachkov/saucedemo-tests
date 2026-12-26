"""Bugs from docs/bug-reports.md, reproduced by tests.

The shop has a special account, problem_user, with bugs built in for practice.
strict=True: when a bug is fixed, the test turns red and reminds to close the report.
"""
import allure
import pytest

from pages.inventory_page import InventoryPage

pytestmark = [allure.feature("Known bugs"), pytest.mark.known_bug]


@pytest.fixture
def problem_inventory(page, login_page) -> InventoryPage:
    login_page.login("problem_user", "secret_sauce")
    inventory_page = InventoryPage(page)
    inventory_page.should_be_opened()
    return inventory_page


@allure.title("BUG-01 Every product has the same picture")
@pytest.mark.xfail(reason="BUG-01", strict=True, raises=AssertionError)
def test_products_have_different_pictures(problem_inventory):
    links = problem_inventory.get_image_links()

    assert len(set(links)) == len(links)


@allure.title("BUG-02 Sorting does not change the order")
@pytest.mark.xfail(reason="BUG-02", strict=True, raises=AssertionError)
def test_problem_user_can_sort_by_price(problem_inventory):
    prices_before = problem_inventory.get_prices()

    problem_inventory.sort_by("Price (low to high)")

    assert problem_inventory.get_prices() == sorted(prices_before)


@allure.title("BUG-03 Last name cannot be entered at checkout")
@pytest.mark.xfail(reason="BUG-03", strict=True, raises=AssertionError)
def test_problem_user_can_enter_last_name(problem_inventory, cart_page, checkout_page):
    problem_inventory.add_to_cart("Sauce Labs Backpack")
    problem_inventory.open_cart()
    cart_page.checkout()

    checkout_page.fill_customer("Test", "User", "050000")

    entered = (checkout_page.first_name.input_value(), checkout_page.last_name.input_value())
    assert entered == ("Test", "User")
