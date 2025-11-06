from pages.base_page import BasePage

class ProductPage(BasePage):
    FREE_SHIPPING_BADGE = 'text="Free Shipping"'

    def is_free_shipping_available(self):
        self.page.wait_for_timeout(3000)  # wait for product details to load
        return self.page.locator(self.FREE_SHIPPING_BADGE).is_visible()
