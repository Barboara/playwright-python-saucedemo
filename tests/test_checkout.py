from playwright.sync_api import expect

from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


def go_to_checkout(logged_in, page) -> CheckoutPage:
    logged_in.add_to_cart("Sauce Labs Backpack")
    logged_in.open_cart()
    CartPage(page).checkout()
    return CheckoutPage(page)


def test_first_name_is_required(logged_in, page):
    checkout = go_to_checkout(logged_in, page)
    checkout.continue_()
    expect(checkout.error).to_have_text("Error: First Name is required")


def test_complete_order_end_to_end(logged_in, page):
    checkout = go_to_checkout(logged_in, page)
    checkout.fill_information("Jana", "Novakova", "73581")
    checkout.continue_()

    expect(checkout.title).to_have_text("Checkout: Overview")
    expect(checkout.subtotal).to_have_text("Item total: $29.99")
    expect(checkout.tax).to_have_text("Tax: $2.40")
    expect(checkout.total).to_have_text("Total: $32.39")

    checkout.finish()
    expect(checkout.title).to_have_text("Checkout: Complete!")
    expect(checkout.complete_header).to_have_text("Thank you for your order!")
