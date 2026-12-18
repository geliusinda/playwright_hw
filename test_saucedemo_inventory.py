from playwright.sync_api import Page, expect

from InventoryPage import InventoryPage
from LoginPage import LoginPage


def test_saucedemo_inventory(page: Page) -> None:
    login = LoginPage(page)
    login.open()
    login.login("standard_user", "secret_sauce")

    catalog = InventoryPage(page)
    expect(catalog.title).to_have_text("Products")
    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")
    expect(catalog.items).to_have_count(6)
    expect(catalog.sort_options).to_have_count(4)

    for value in ("za", "az", "lohi", "hilo"):
        catalog.sort_by(value)
        assert catalog.get_sort_options() == value
        if value in ("az", "za"):
            names = catalog.item_name(catalog.items).all_inner_texts()
            assert names == sorted(names, key=str.lower, reverse=value == "za")
        else:
            labels = catalog.item_price(catalog.items).all_inner_texts()
            prices = [float(label.removeprefix("$")) for label in labels]
            assert prices == sorted(prices, reverse=value == "hilo")

    name = "Sauce Labs Backpack"
    backpack = catalog.get_item(name)
    expect(backpack).to_have_count(1)
    expect(catalog.item_description(backpack)).to_contain_text("Sly Pack")
    expect(catalog.item_price(backpack)).to_have_text("$29.99")
    catalog.add_to_cart(name)
    expect(catalog.cart_badge).to_have_text("1")
    cart = catalog.open_cart()
    expect(cart.page).to_have_url("https://www.saucedemo.com/cart.html")
    expect(cart.item_names).to_have_text([name])
