import pytest
from playwright.sync_api import Page, expect

from InventoryPage import InventoryPage
from LoginPage import LoginPage


@pytest.mark.parametrize("sort_option", ["az", "za", "lohi", "hilo"])
def test_sort_products(page: Page, sort_option: str) -> None:
    login_page = LoginPage(page)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    inventory_page = InventoryPage(page)
    inventory_page.sort_by(sort_option)

    assert inventory_page.get_sort_options() == sort_option


@pytest.mark.parametrize(
    "products",
    [
        ["Sauce Labs Backpack"],
        ["Sauce Labs Bike Light", "Sauce Labs Bolt T-Shirt", "Sauce Labs Backpack"],
    ],
    ids=["one-item", "three-items"],
)
def test_add_items_and_open_cart(page: Page, products: list[str]) -> None:
    login_page = LoginPage(page)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    inventory_page = InventoryPage(page)
    expect(inventory_page.shopping_cart).to_be_visible()
    expect(inventory_page.cart_badge).to_be_hidden()

    for count, product in enumerate(products, start=1):
        inventory_page.add_to_cart(product)
        expect(inventory_page.cart_badge).to_be_visible()
        expect(inventory_page.cart_badge).to_have_text(str(count))

    cart_page = inventory_page.open_cart()
    expect(cart_page.page).to_have_url("https://www.saucedemo.com/cart.html")
    expect(cart_page.title).to_have_text("Your Cart")
    expect(cart_page.item_names).to_have_count(len(products))
    assert sorted(cart_page.item_names.all_inner_texts()) == sorted(products)
