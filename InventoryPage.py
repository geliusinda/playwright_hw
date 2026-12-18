from playwright.sync_api import Locator, Page

from CartPage import CartPage


class InventoryPage:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.title = page.locator('[data-test="title"]')

        self.sort_container = page.locator('[data-test="product-sort-container"]')
        self.sort_options = self.sort_container.locator("option")

        self.items = page.locator('[data-test="inventory-item"]')
        self.shopping_cart = page.locator('[data-test="shopping-cart-link"]')
        self.cart_badge = page.locator('[data-test="shopping-cart-badge"]')

    def get_title(self) -> str:
        return self.title.inner_text()

    def get_url(self) -> str:
        return self.page.url

    def get_sort_options(self) -> str:
        return self.sort_container.input_value()

    def sort_by(self, value: str) -> None:
        self.sort_container.select_option(value=value)

    def get_item(self, name: str) -> Locator:
        title = self.page.locator('[data-test="inventory-item-name"]').and_(
            self.page.get_by_text(name, exact=True)
        )
        return self.items.filter(has=title)

    def item_name(self, item: Locator) -> Locator:
        return item.locator('[data-test="inventory-item-name"]')

    def item_description(self, item: Locator) -> Locator:
        return item.locator('[data-test="inventory-item-desc"]')

    def item_price(self, item: Locator) -> Locator:
        return item.locator('[data-test="inventory-item-price"]')

    def add_to_cart_button(self, item: Locator) -> Locator:
        return item.locator('[data-test^="add-to-cart-"]')

    def add_to_cart(self, name: str) -> None:
        self.add_to_cart_button(self.get_item(name)).click()

    def open_cart(self) -> CartPage:
        self.shopping_cart.click()
        return CartPage(self.page)
