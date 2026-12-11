
class CartPage:

    def __init__(self, page):
        self.page = page

        self.cart_item = page.locator(
            ".inventory_item_name"
        )

        self.checkout_button = page.locator(
            '[data-test="checkout"]'
        )

    def verify_product_in_cart(self):
        return self.cart_item.inner_text()

    def proceed_to_checkout(self):
        self.checkout_button.click()
