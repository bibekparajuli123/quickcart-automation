import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage

VALID_USER     = "standard_user"
VALID_PASS     = "secret_sauce"
LOCKED_USER    = "locked_out_user"
INVALID_USER   = "invalid_user"
INVALID_PASS   = "wrong_password"


@pytest.mark.login
@pytest.mark.smoke
def test_login_valid_credentials(driver, base_url):
    """TC-001: Login with valid credentials should open products page."""
    login = LoginPage(driver)
    login.load(base_url)
    login.login(VALID_USER, VALID_PASS)

    inventory = InventoryPage(driver)
    assert inventory.get_page_title() == "Products", \
        "Expected 'Products' page after valid login"


@pytest.mark.login
def test_login_invalid_password(driver, base_url):
    """TC-002: Login with wrong password shows error banner."""
    login = LoginPage(driver)
    login.load(base_url)
    login.login(VALID_USER, INVALID_PASS)

    assert login.is_error_visible(), "Error banner not displayed"
    assert "Username and password do not match" in login.get_error_message()


@pytest.mark.login
def test_login_locked_out_user(driver, base_url):
    """TC-003: Locked-out user sees 'locked out' error."""
    login = LoginPage(driver)
    login.load(base_url)
    login.login(LOCKED_USER, VALID_PASS)

    assert "locked out" in login.get_error_message().lower()


@pytest.mark.login
@pytest.mark.regression
def test_login_empty_fields(driver, base_url):
    """TC-004: Empty username shows 'Username is required' error."""
    login = LoginPage(driver)
    login.load(base_url)
    login.click_login()

    assert "Username is required" in login.get_error_message()

@pytest.mark.login
def test_login_sql_injection_attempt(driver, base_url):
    """TC-013: SQL injection string in username should be rejected safely."""
    login = LoginPage(driver)
    login.load(base_url)
    login.login("' OR 1=1--", "anything")
    assert login.is_error_visible(), "Injection attempt should not log in"

@pytest.mark.login
def test_login_whitespace_only(driver, base_url):
    """TC-014: Whitespace-only credentials should fail login."""
    login = LoginPage(driver)
    login.load(base_url)
    login.login("   ", "   ")
    assert login.is_error_visible(), "Whitespace-only login should fail"