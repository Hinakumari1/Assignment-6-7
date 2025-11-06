from pages.home_page import HomePage
from pages.search_results_page import SearchResultsPage
from pages.product_page import ProductPage

def test_search_and_filters(page):
    home = HomePage(page)
    search_results = SearchResultsPage(page)
    product = ProductPage(page)

    home.open_homepage()
    home.search_item("electronics")

    search_results.verify_results_loaded()
