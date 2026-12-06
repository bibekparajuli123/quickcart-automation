from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CheckoutPage(BasePage):
    """Page Object for the checkout flow (info + overview + complete)."""

    # ---- Step 1: Your Information ----
    FIRST_NAME  = (By.ID, "first-name")
    LAST_NAME   = (By.ID, "last-name")
    POSTAL_CODE = (By.ID, "postal-code")
    CONTINUE    = (By.ID, "continue")
    ERROR_MSG   = (By.CSS_SELECTOR, "h3[data-test='error']")

    # ---- Step 2: Overview ----
    FINISH_BTN  = (By.ID, "finish")
    ITEM_TOTAL  = (By.CLASS_NAME, "summary_subtotal_label")

    # ---- Step 3: Complete ----
    COMPLETE_HDR = (By.CLASS_NAME, "complete-header")
    BACK_HOME    = (By.ID, "back-to-products")

    # ---- Actions ----
    def fill_customer_info(self, first, last, zip_code):
        """Fill the customer information form."""
        self.type_text(self.FIRST_NAME, first)
        self.type_text(self.LAST_NAME, last)
        self.type_text(self.POSTAL_CODE, zip_code)

    def click_continue(self):
        """Click Continue to proceed to overview."""
        self.click(self.CONTINUE)

    def click_finish(self):
        """Click Finish to place the order."""
        self.click(self.FINISH_BTN)

    def get_complete_message(self):
        """Return 'Thank you for your order!' text."""
        return self.get_text(self.COMPLETE_HDR)

    def get_error_message(self):
        """Return validation error text."""
        return self.get_text(self.ERROR_MSG)

    def click_back_home(self):
        """Return to products page after order."""
        self.click(self.BACK_HOME)