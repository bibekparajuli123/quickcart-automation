from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class InventoryPage(BasePage):
    """Page Object for the products/inventory page shown after login."""

    # ---- Locators ----
    PAGE_TITLE      = (By.CLASS_NAME, "title")
    CART_ICON       = (By.CLASS_NAME, "shopping_cart_link")
    CART_BADGE      = (By.CLASS_NAME, "shopping_cart_badge")
    SORT_DROPDOWN   = (By.CLASS_NAME, "product_sort_container")
    INVENTORY_ITEMS = (By.CLASS_NAME, "inventory_item")
    FIRST_ITEM_NAME = (By.CLASS_NAME, "inventory_item_name")
    ADD_TO_CART_BTN = (By.CSS_SELECTOR, "button.btn_inventory")
    MENU_BUTTON     = (By.ID, "react-burger-menu-btn")
    LOGOUT_LINK     = (By.ID, "logout_sidebar_link")

    # ---- Actions ----
    def get_page_title(self):
        """Return the 'Products' header text."""
        return self.get_text(self.PAGE_TITLE)

    def get_item_count(self):
        """Return number of products displayed."""
        return len(self.driver.find_elements(*self.INVENTORY_ITEMS))

    def add_first_item_to_cart(self):
        """Click 'Add to cart' on the first product."""
        self.click(self.ADD_TO_CART_BTN)

    def get_cart_badge_count(self):
        """Return cart badge number as int (0 if no badge)."""
        if self.is_visible(self.CART_BADGE, timeout=2):
            return int(self.get_text(self.CART_BADGE))
        return 0

    def open_cart(self):
        """Click the cart icon."""
        self.click(self.CART_ICON)

    def sort_by(self, value):
        """Sort products. Values: 'az', 'za', 'lohi', 'hilo'."""
        from selenium.webdriver.support.ui import Select
        Select(self.find(self.SORT_DROPDOWN)).select_by_value(value)

    def get_first_item_name(self):
        """Return name of first product."""
        return self.get_text(self.FIRST_ITEM_NAME)

    def logout(self):
        """Open menu and click Logout."""
        self.click(self.MENU_BUTTON)
        self.click(self.LOGOUT_LINK)