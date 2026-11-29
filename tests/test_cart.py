from playwright.sync_api import expect

from pages.cart_page import CartPage

BACKPACK = "Sauce Labs Backpack"
BIKE_LIGHT = "Sauce Labs Bike Light"


def test_add_product_updates_badge(logged_in):
    logged_in.add_to_cart(BACKPACK)
    expect(logged_in.cart_badge).to_have_text("1")


def test_add_two_products(logged_in):
    logged_in.add_to_cart(BACKPACK)
    logged_in.add_to_cart(BIKE_LIGHT)
    expect(logged_in.cart_badge).to_have_text("2")


def test_remove_product_hides_badge(logged_in):
    logged_in.add_to_cart(BACKPACK)
    logged_in.remove_from_cart(BACKPACK)
    expect(logged_in.cart_badge).to_have_count(0)


def test_cart_shows_added_product(logged_in, page):
    logged_in.add_to_cart(BACKPACK)
    logged_in.open_cart()
    cart = CartPage(page)
    expect(cart.title).to_have_text("Your Cart")
    expect(cart.item_names).to_have_text([BACKPACK])
    expect(cart.quantities).to_have_text(["1"])
