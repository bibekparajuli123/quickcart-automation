from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CartPage(BasePage):
    """Page Object for the shopping cart page."""

    # ---- Locators ----
    PAGE_TITLE     = (By.CLASS_NAME, "title")
    CART_ITEMS     = (By.CLASS_NAME, "cart_item")
    ITEM_NAMES     = (By.CLASS_NAME, "inventory_item_name")
    REMOVE_BUTTON  = (By.CSS_SELECTOR, "button.cart_button")
    CHECKOUT_BTN   = (By.ID, "checkout")
    CONTINUE_SHOP  = (By.ID, "continue-shopping")

    # ---- Actions ----
    def get_page_title(self):
        """Return 'Your Cart' header text."""
        return self.get_text(self.PAGE_TITLE)

    def get_cart_item_count(self):
        """Return number of items in the cart."""
        return len(self.driver.find_elements(*self.CART_ITEMS))

    def get_cart_item_names(self):
        """Return list of item names in cart."""
        elements = self.driver.find_elements(*self.ITEM_NAMES)
        return [el.text for el in elements]

    def remove_first_item(self):
        """Click Remove on the first cart item."""
        self.click(self.REMOVE_BUTTON)

    def click_checkout(self):
        """Click the Checkout button."""
        self.click(self.CHECKOUT_BTN)

    def is_cart_empty(self):
        """Return True if no items present."""
        return self.get_cart_item_count() == 0