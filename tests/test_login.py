import allure
import pytest
from playwright.sync_api import expect

from pages.inventory_page import InventoryPage

pytestmark = allure.feature("Login")


@pytest.mark.smoke
@allure.title("TC-01 Standard user logs in and sees products")
def test_standard_user_can_login(page, login_page):
    login_page.login("standard_user", "secret_sauce")

    InventoryPage(page).should_be_opened()


@pytest.mark.negative
@allure.title("TC-02 Login is refused: {error}")
@pytest.mark.parametrize(
    "username, password, error",
    [
        ("standard_user", "wrong", "Username and password do not match"),
        ("locked_out_user", "secret_sauce", "this user has been locked out"),
        ("", "secret_sauce", "Username is required"),
        ("standard_user", "", "Password is required"),
    ],
    ids=["wrong-password", "locked-user", "empty-username", "empty-password"],
)
def test_login_is_refused(page, login_page, username, password, error):
    login_page.login(username, password)

    login_page.should_have_error(error)
    expect(page).to_have_url("/")


@pytest.mark.negative
@allure.title("TC-03 Product list is closed for a guest")
def test_guest_cannot_open_products(page, login_page):
    page.goto("/inventory.html")

    login_page.should_have_error("You can only access '/inventory.html' when you are logged in")


@allure.title("TC-14 After logout the shop is closed, browser Back does not help")
def test_logout_closes_the_shop(page, login_page, inventory_page):
    inventory_page.logout()
    expect(login_page.login_button).to_be_visible()

    page.go_back()

    expect(login_page.login_button).to_be_visible()
    expect(inventory_page.items).to_have_count(0)
