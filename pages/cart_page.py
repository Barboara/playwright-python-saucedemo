from playwright.sync_api import Page


class CartPage:
    def __init__(self, page: Page):
        self.page = page
        self.title = page.locator('[data-test="title"]')
        self.item_names = page.locator('[data-test="inventory-item-name"]')
        self.quantities = page.locator('[data-test="item-quantity"]')
        self.checkout_button = page.locator('[data-test="checkout"]')

    def checkout(self):
        self.checkout_button.click()
