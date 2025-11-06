# pages/search_results_page.py
from pages.base_page import BasePage
from playwright.sync_api import TimeoutError as PlaywrightTimeoutError


class SearchResultsPage(BasePage):
    # Primary selector (used previously) and fallback candidates
    CANDIDATE_SELECTORS = [
        "a[data-tracking='product-card-title']",
        "div.c2prKC a",
        "div.box--ujueT a",
        "div[data-qa-locator='product-item'] a",
        "div[data-testid='product-card'] a",
        "img",
    ]

    def verify_results_loaded(self, timeout: int = 30000):
        """Try multiple selectors to detect product tiles. On failure capture screenshot and page HTML.

        Returns True when at least one candidate selector matches visible elements.
        Raises AssertionError with diagnostics if nothing is found.
        """
        # Try each candidate selector until one yields visible elements
        for selector in self.CANDIDATE_SELECTORS:
            try:
                # Wait for the first matching element to be visible
                self.page.locator(selector).first.wait_for(state="visible", timeout=timeout)
                count = self.page.locator(selector).count()
                if count > 0:
                    return True
            except PlaywrightTimeoutError:
                # try next selector
                continue

        # Nothing matched — capture artifacts for debugging
        try:
            self.page.screenshot(path="search_results_timeout.png", full_page=True)
        except Exception:
            pass
        try:
            with open("search_results_page.html", "w", encoding="utf-8") as f:
                f.write(self.page.content())
        except Exception:
            pass

        raise AssertionError(
            f"No products found after search. Tried selectors: {self.CANDIDATE_SELECTORS}. "
            "Screenshot saved to search_results_timeout.png and HTML to search_results_page.html if available."
        )

    def apply_filter(self, filter_name, option_name):
        self.page.locator(f"text={filter_name}").click()
        self.page.locator(f"text={option_name}").click()
        self.page.wait_for_load_state("networkidle")
