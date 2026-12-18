from playwright.sync_api import Page


class CartPage:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.title = page.locator('[data-test="title"]')
        self.cart_list = page.locator('[data-test="cart-list"]')
        self.item_names = self.cart_list.locator('[data-test="inventory-item-name"]')
