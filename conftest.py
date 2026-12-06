import os
import pytest
from datetime import datetime
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager

BASE_URL = "https://www.saucedemo.com"   # demo e-commerce site (stand-in for QuickCart)
SCREENSHOT_DIR = "reports/screenshots"


@pytest.fixture(scope="function")
def driver():
    """Create a fresh Chrome driver for each test."""
    options = Options()
    options.add_argument("--start-maximized")
    # options.add_argument("--headless")   # uncomment to run headless

    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)
    driver.implicitly_wait(5)

    yield driver

    driver.quit()


@pytest.fixture
def base_url():
    """Expose base URL to tests."""
    return BASE_URL


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Capture screenshot automatically when a test fails."""
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        driver = item.funcargs.get("driver", None)
        if driver:
            os.makedirs(SCREENSHOT_DIR, exist_ok=True)
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            path = f"{SCREENSHOT_DIR}/{item.name}_{timestamp}.png"
            driver.save_screenshot(path)
            print(f"\n[Screenshot saved] {path}")