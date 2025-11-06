# pages/home_page.py
from pages.base_page import BasePage
from playwright.sync_api import TimeoutError as PlaywrightTimeoutError, Error as PlaywrightError


class HomePage(BasePage):
    SEARCH_BOX = "input#q"
    SEARCH_BUTTON = "button.search-box__button--1oH7"

    def open_homepage(self):
        print("Opening Daraz homepage...")
        try:
            # Load Daraz with higher timeout
            self.page.goto("https://www.daraz.pk/", wait_until="domcontentloaded", timeout=60000)
            self.close_popup_if_present()
            self.page.wait_for_selector(self.SEARCH_BOX, timeout=60000)
            print("Daraz homepage loaded successfully.")
        except PlaywrightTimeoutError:
            print("Failed to load Daraz homepage — search box not found.")
            try:
                self.page.screenshot(path="daraz_homepage_timeout.png", full_page=True)
            except Exception:
                pass
            raise
        except PlaywrightError as e:
            # Capture diagnostic artifacts for navigation/network errors (e.g., DNS failure)
            print(f"Navigation error when opening Daraz homepage: {e}")
            try:
                self.page.screenshot(path="daraz_homepage_nav_error.png", full_page=True)
            except Exception:
                pass
            try:
                with open("daraz_homepage_error.html", "w", encoding="utf-8") as f:
                    f.write(self.page.content())
            except Exception:
                pass
            # Re-raise so the test fails with the original error
            raise

    def search_item(self, item_name):
        print(f"Searching for '{item_name}'...")
        self.page.fill(self.SEARCH_BOX, item_name)
        # Use a navigation-aware wait: pressing Enter normally triggers a navigation to results
        try:
            with self.page.expect_navigation(timeout=60000):
                self.page.press(self.SEARCH_BOX, "Enter")
        except PlaywrightTimeoutError:
            # If navigation didn't happen within timeout, fall back and let the results verifier handle it
            print("Warning: navigation after search did not complete within timeout; continuing to verification step.")

        # As an additional check, wait for the catalog/results URL pattern if navigation did occur
        try:
            self.page.wait_for_url("**/catalog/**", timeout=60000)
        except PlaywrightTimeoutError:
            # It's okay — verify_results_loaded will perform selector-based checks and capture diagnostics
            pass
        print(f"Search results loaded for '{item_name}'.")

    def close_popup_if_present(self):
        """Close region/language popups if visible."""
        try:
            popup_close = self.page.locator("button[aria-label='close'], .air__modal__close, .close").first
            if popup_close.is_visible():
                popup_close.click()
                print("Closed popup successfully.")
        except Exception:
            print("No popup detected.")
