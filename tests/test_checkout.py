import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage

VALID_USER = "standard_user"
VALID_PASS = "secret_sauce"


def _goto_checkout(driver, base_url):
    """Helper: login → add item → cart → checkout step 1."""
    LoginPage(driver).load(base_url)
    LoginPage(driver).login(VALID_USER, VALID_PASS)
    inv = InventoryPage(driver)
    inv.add_first_item_to_cart()
    inv.open_cart()
    CartPage(driver).click_checkout()
    return CheckoutPage(driver)


@pytest.mark.checkout
@pytest.mark.smoke
def test_checkout_complete_flow(driver, base_url):
    """TC-009: Full checkout with valid data shows success message."""
    checkout = _goto_checkout(driver, base_url)
    checkout.fill_customer_info("John", "Doe", "560001")
    checkout.click_continue()
    checkout.click_finish()

    msg = checkout.get_complete_message()
    assert "Thank you for your order" in msg, f"Unexpected msg: {msg}"


@pytest.mark.checkout
def test_checkout_missing_first_name(driver, base_url):
    """TC-010: Empty first name shows validation error."""
    checkout = _goto_checkout(driver, base_url)
    checkout.fill_customer_info("", "Doe", "560001")
    checkout.click_continue()

    assert "First Name is required" in checkout.get_error_message()


@pytest.mark.checkout
def test_checkout_missing_postal_code(driver, base_url):
    """TC-011: Empty postal code shows validation error."""
    checkout = _goto_checkout(driver, base_url)
    checkout.fill_customer_info("John", "Doe", "")
    checkout.click_continue()

    assert "Postal Code is required" in checkout.get_error_message()


@pytest.mark.checkout
@pytest.mark.regression
def test_back_home_after_order(driver, base_url):
    """TC-012: After order, 'Back Home' returns to products page."""
    checkout = _goto_checkout(driver, base_url)
    checkout.fill_customer_info("Jane", "Smith", "110001")
    checkout.click_continue()
    checkout.click_finish()
    checkout.click_back_home()

    inv = InventoryPage(driver)
    assert inv.get_page_title() == "Products"