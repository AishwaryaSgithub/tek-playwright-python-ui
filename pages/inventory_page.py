
class InventoryPage:

    def __init__(self, page):
        self.page = page

        self.inventory_container = page.locator(
            ".inventory_list"
        )

        self.backpack = page.locator(
            '[data-test="add-to-cart-sauce-labs-backpack"]'
        )

        self.cart_icon = page.locator(
            ".shopping_cart_link"
        )

    def verify_inventory_page(self):
        self.inventory_container.wait_for(
            state="visible"
        )

    def add_backpack_to_cart(self):
        self.backpack.click()

    def open_cart(self):
        self.cart_icon.click()
