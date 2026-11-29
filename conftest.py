import pytest

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage

BASE_URL = "https://www.saucedemo.com/"
PASSWORD = "secret_sauce"


@pytest.fixture
def login_page(page):
    login = LoginPage(page)
    login.open(BASE_URL)
    return login


@pytest.fixture
def logged_in(login_page, page):
    """Logs in as standard_user and returns the inventory page."""
    login_page.login("standard_user", PASSWORD)
    return InventoryPage(page)
