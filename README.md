# QuickCart Automation Suite

Automated UI test suite for the QuickCart e-commerce application, built with **Python + Selenium WebDriver + pytest** using the **Page Object Model (POM)** design pattern.

> Demo target: https://www.saucedemo.com (public e-commerce demo used as a stand-in for QuickCart)

## Tech Stack
| Tool | Version |
|------|---------|
| Python | 3.13+ |
| Selenium | 4.15.2 |
| pytest | 7.4.3 |
| pytest-html | 4.1.1 |
| webdriver-manager | 4.0.2+ |
| Browser | Google Chrome (latest) |

## Folder Structure

```text
week-3/
├── pages/                  # Page Object Model classes
│   ├── base_page.py        # Shared helpers (wait, click, type)
│   ├── login_page.py
│   ├── inventory_page.py
│   ├── cart_page.py
│   └── checkout_page.py
├── tests/                  # Test cases (14 total)
│   ├── test_login.py       # 6 tests
│   ├── test_cart.py        # 4 tests
│   └── test_checkout.py    # 4 tests
├── reports/                # HTML report + failure screenshots
├── conftest.py             # driver fixture + screenshot-on-failure hook
├── pytest.ini              # pytest config + markers
├── requirements.txt
└── README.md

## How to Run
# Run all tests
pytest -v

# Run only smoke tests
pytest -m smoke -v

# Run only login tests
pytest -m login -v

# Run a single file
pytest tests/test_cart.py -v

HTML report is auto-generated at reports/report.html

ID             	Test	                Type
TC-001	Login with valid credentials	Smoke
TC-002	Login with wrong password	Negative
TC-003	Locked-out user error	Negative
TC-004	Login with empty fields	Boundary
TC-005	Add item increments badge	Smoke
TC-006	Cart shows added item	Functional
TC-007	Remove item empties cart	Functional
TC-008	Cart persists after navigation	Regression
TC-009	Full checkout flow	Smoke / E2E
TC-010	Checkout missing first name	Negative
TC-011	Checkout missing postal code	Negative
TC-012	Back home after order	Regression
TC-013	Login with SQL injection string	Error Guessing / Security
TC-014	Login with whitespace-only fields	Error Guessing / Boundary


# Features
Page Object Model for maintainable locators
Explicit waits (WebDriverWait) — no time.sleep
Auto screenshot on failure → reports/screenshots/
Markers for smoke / regression / feature filtering
Self-contained HTML report via pytest-html

# Known Limitations
Requires internet access (targets live demo site)
Chrome must be installed; driver auto-managed by webdriver-manager
Tests run sequentially; parallel execution available via -n auto (pytest-xdist)

Author
Bibek Parajuli — QA Analyst Intern, Yuva Intern
EOF