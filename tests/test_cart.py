import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage

VALID_USER = "standard_user"
VALID_PASS = "secret_sauce"


def _login_and_open_cart(driver, base_url):
    """Helper: login then open cart page."""
    LoginPage(driver).load(base_url)
    LoginPage(driver).login(VALID_USER, VALID_PASS)
    InventoryPage(driver).open_cart()
    return CartPage(driver)


@pytest.mark.cart
@pytest.mark.smoke
def test_add_one_item_increments_badge(driver, base_url):
    """TC-005: Adding 1 item shows badge count = 1."""
    LoginPage(driver).load(base_url)
    LoginPage(driver).login(VALID_USER, VALID_PASS)

    inventory = InventoryPage(driver)
    assert inventory.get_cart_badge_count() == 0, "Cart should start empty"
    inventory.add_first_item_to_cart()
    assert inventory.get_cart_badge_count() == 1, "Badge should show 1"


@pytest.mark.cart
def test_cart_page_shows_added_item(driver, base_url):
    """TC-006: Item added shows in cart page with correct name."""
    LoginPage(driver).load(base_url)
    LoginPage(driver).login(VALID_USER, VALID_PASS)

    inventory = InventoryPage(driver)
    first_name = inventory.get_first_item_name()
    inventory.add_first_item_to_cart()

    cart = _login_and_open_cart(driver, base_url)
    names = cart.get_cart_item_names()
    assert first_name in names, f"'{first_name}' missing from cart {names}"
    assert cart.get_cart_item_count() == 1


@pytest.mark.cart
def test_remove_item_empties_cart(driver, base_url):
    """TC-007: Removing item empties the cart."""
    LoginPage(driver).load(base_url)
    LoginPage(driver).login(VALID_USER, VALID_PASS)

    inventory = InventoryPage(driver)
    inventory.add_first_item_to_cart()
    inventory.open_cart()

    cart = CartPage(driver)
    cart.remove_first_item()
    assert cart.is_cart_empty(), "Cart should be empty after remove"


@pytest.mark.cart
@pytest.mark.regression
def test_cart_persists_after_navigation(driver, base_url):
    """TC-008: Cart badge persists after navigating back."""
    LoginPage(driver).load(base_url)
    LoginPage(driver).login(VALID_USER, VALID_PASS)

    inventory = InventoryPage(driver)
    inventory.add_first_item_to_cart()
    inventory.open_cart()

    driver.back()  # back to products

    inventory2 = InventoryPage(driver)
    assert inventory2.get_cart_badge_count() == 1, "Badge should persist"