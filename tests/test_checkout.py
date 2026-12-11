
from playwright.sync_api import expect

from config.config import USERNAME, PASSWORD

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage

from test_data.test_data import (
    FIRST_NAME,
    LAST_NAME,
    POSTAL_CODE,
    EXPECTED_PRODUCT,
    EXPECTED_CONFIRMATION
)


def test_saucedemo_end_to_end_checkout(page):

    # Step 1: Login
    login_page = LoginPage(page)

    login_page.navigate()

    login_page.login(USERNAME, PASSWORD)

    # Step 2: Verify inventory page
    inventory_page = InventoryPage(page)

    inventory_page.verify_inventory_page()

    expect(inventory_page.inventory_container).to_be_visible()

    # Step 3: Add product to cart
    inventory_page.add_backpack_to_cart()

    # Step 4: Open cart
    inventory_page.open_cart()

    cart_page = CartPage(page)

    # Step 5: Verify product in cart
    assert (
        cart_page.verify_product_in_cart()
        == EXPECTED_PRODUCT
    )

    # Step 6: Proceed to checkout
    cart_page.proceed_to_checkout()

    checkout_page = CheckoutPage(page)

    # Step 7: Enter customer information
    checkout_page.enter_customer_details(
        FIRST_NAME,
        LAST_NAME,
        POSTAL_CODE
    )

    checkout_page.continue_checkout()

    # Step 8: Finish checkout
    checkout_page.finish_checkout()

    # Step 9: Verify successful order
    expect(
        checkout_page.confirmation_message
    ).to_have_text(EXPECTED_CONFIRMATION)
