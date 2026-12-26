import pytest
from playwright.sync_api import Page

from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage

# Public demo account, it is printed on the login page of the shop.
STANDARD_USER = "standard_user"
PASSWORD = "secret_sauce"


@pytest.fixture(scope="session", autouse=True)
def use_data_test_attribute(playwright):
    """The shop marks elements with data-test, so get_by_test_id should read it."""
    playwright.selectors.set_test_id_attribute("data-test")


@pytest.fixture
def login_page(page: Page) -> LoginPage:
    login_page = LoginPage(page)
    login_page.open()
    return login_page


@pytest.fixture
def inventory_page(page: Page, login_page: LoginPage) -> InventoryPage:
    """Product list with the standard user already logged in."""
    login_page.login(STANDARD_USER, PASSWORD)
    inventory_page = InventoryPage(page)
    inventory_page.should_be_opened()
    return inventory_page


@pytest.fixture
def cart_page(page: Page) -> CartPage:
    return CartPage(page)


@pytest.fixture
def checkout_page(page: Page) -> CheckoutPage:
    return CheckoutPage(page)
