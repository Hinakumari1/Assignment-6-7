# 🛒 Daraz Automation (Playwright + Pytest)

This small project uses **Playwright** and **Pytest** to automate a basic product search on [Daraz](https://www.daraz.pk).  
It opens the site, performs a search, and checks that search results appear — perfect for learning or quick testing.

---

## ⚙️ Requirements
- Windows (tested)
- Python 3.8 or newer (uses 3.12 here)
- Internet connection (Playwright needs it to load pages)
- Git (optional)

---

## 🚀 Setup Steps (PowerShell)

Open PowerShell in your project folder, e.g. `D:\daraz_automation`, and run:

```powershell
# 1️⃣ Create and activate a virtual environment
python -m venv venv
.\venv\Scripts\Activate.ps1

# 2️⃣ Install dependencies
pip install -r requirements.txt

# 3️⃣ Install Playwright browsers (needed only once)
python -m playwright install
```

If you’re behind a proxy, make sure to configure proxy settings before running the last command.

---

## 🧪 Run the Tests

Run **all tests** (creates an HTML report):

```powershell
pytest -v --html=report.html --self-contained-html
```

Run **a single test** (in visible browser mode):

```powershell
pytest tests/test_daraz.py::test_search_and_filters -v --headed --html=report.html --self-contained-html
```

By default, Playwright will use **Chromium** and the test will use the page objects in the `pages/` folder.

---

## 🐞 Debugging Tips

If a test fails, look in your project folder for:
- `search_results_timeout.png` / `search_results_page.html` → Search page didn’t load in time  
- `daraz_homepage_nav_error.png` / `daraz_homepage_error.html` → Problem opening homepage  
- `daraz_homepage_timeout.png` → Homepage search box didn’t appear  

You can also check `report.html` for full details and screenshots.

---

## 💡 Useful Notes
- Use `--headed` to **see the browser** during the test (helpful for debugging).
- If you get **network errors** like `net::ERR_NAME_NOT_RESOLVED`, check your internet or DNS:
  ```powershell
  nslookup www.daraz.pk
  Resolve-DnsName www.daraz.pk
  ping www.daraz.pk
  ```
- If your normal browser works but Playwright doesn’t, try running it with a **proxy** or set proxy environment variables.

---

## 🧭 Code Overview
| File | Purpose |
|------|----------|
| `pages/base_page.py` | Common helper for all pages |
| `pages/home_page.py` | Opens homepage and performs search |
| `pages/search_results_page.py` | Detects search results and applies filters |
| `pages/product_page.py` | Simple checks for product details |
| `tests/test_daraz.py` | Example test using all the pages together |

---

## 🚧 Future Ideas
- Add a **debug mode** to control when screenshots and logs are saved  
- Add **GitHub Actions** to run tests automatically in CI  
- Add more tests for filters, sorting, and product pages  
