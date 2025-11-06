# pages/base_page.py
class BasePage:
    def __init__(self, page):
        self.page = page

    def click(self, selector):
        self.page.locator(selector).click(timeout=10000)

    def fill(self, selector, text):
        self.page.locator(selector).fill(text)

    def get_text(self, selector):
        return self.page.locator(selector).inner_text()

    def wait_for_selector(self, selector, timeout=10000):
        self.page.locator(selector).wait_for(timeout=timeout)
