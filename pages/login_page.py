from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class LoginPage(BasePage):
    """Page Object for the Saucedemo login page."""

    # ---- Locators ----
    USERNAME_INPUT = (By.ID, "user-name")
    PASSWORD_INPUT = (By.ID, "password")
    LOGIN_BUTTON   = (By.ID, "login-button")
    ERROR_MESSAGE  = (By.CSS_SELECTOR, "h3[data-test='error']")

    # ---- Actions ----
    def load(self, base_url):
        """Open the login page."""
        self.open(base_url)

    def enter_username(self, username):
        """Type into username field."""
        self.type_text(self.USERNAME_INPUT, username)

    def enter_password(self, password):
        """Type into password field."""
        self.type_text(self.PASSWORD_INPUT, password)

    def click_login(self):
        """Click the Login button."""
        self.click(self.LOGIN_BUTTON)

    def login(self, username, password):
        """Full login flow in one method."""
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()

    def get_error_message(self):
        """Return the visible error text (if any)."""
        return self.get_text(self.ERROR_MESSAGE)

    def is_error_visible(self):
        """Return True if error banner is displayed."""
        return self.is_visible(self.ERROR_MESSAGE)