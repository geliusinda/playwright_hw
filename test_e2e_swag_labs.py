import pytest
from playwright.sync_api import Page, expect


@pytest.mark.parametrize(
    "username, password",
    [
        ("standard_user", "secret_sauce"),
        ("locked_out_user", "secret_sauce"),
        ("performance_glitch_user", "secret_sauce"),
    ],
)
def test_login_and_purchase(page: Page, username: str, password: str) -> None:
    page.goto("https://www.saucedemo.com/")
    page.locator('[data-test="username"]').fill(username)
    page.locator('[data-test="password"]').fill(password)
    page.locator('[data-test="login-button"]').click()

    if username == "locked_out_user":
        error = page.locator('[data-test="error"]')
        expect(error).to_be_visible()
        expect(error).to_have_text(
            "Epic sadface: Sorry, this user has been locked out."
        )
        return

    expect(page).to_have_url(
        "https://www.saucedemo.com/inventory.html",
        timeout=15_000,
    )

    page.locator('[data-test="add-to-cart-sauce-labs-bolt-t-shirt"]').click()
    page.locator('[data-test="shopping-cart-link"]').click()

    expect(page).to_have_url("https://www.saucedemo.com/cart.html")
    expect(
        page.get_by_text("Sauce Labs Bolt T-Shirt", exact=True)
    ).to_be_visible()

    page.locator('[data-test="checkout"]').click()
    page.locator('[data-test="firstName"]').fill("Lina")
    page.locator('[data-test="lastName"]').fill("Tester")
    page.locator('[data-test="postalCode"]').fill("27587")
    page.locator('[data-test="continue"]').click()
    page.locator('[data-test="finish"]').click()

    expect(page.locator('[data-test="complete-header"]')).to_have_text(
        "Thank you for your order!"
    )