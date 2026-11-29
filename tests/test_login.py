import pytest
from playwright.sync_api import expect

from conftest import PASSWORD


def test_login_valid_user(login_page, page):
    login_page.login("standard_user", PASSWORD)
    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")
    expect(page.locator('[data-test="title"]')).to_have_text("Products")


def test_login_locked_out_user(login_page):
    login_page.login("locked_out_user", PASSWORD)
    expect(login_page.error).to_have_text("Epic sadface: Sorry, this user has been locked out.")


@pytest.mark.parametrize(
    "username, password, message",
    [
        ("", "", "Epic sadface: Username is required"),
        ("standard_user", "", "Epic sadface: Password is required"),
        ("standard_user", "wrong", "Epic sadface: Username and password do not match any user in this service"),
    ],
)
def test_login_validation(login_page, username, password, message):
    login_page.login(username, password)
    expect(login_page.error).to_have_text(message)


def test_logout(logged_in, page):
    logged_in.logout()
    expect(page.locator('[data-test="login-button"]')).to_be_visible()
