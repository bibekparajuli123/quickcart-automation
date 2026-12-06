from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:
    """Parent class for all page objects. Holds shared helpers."""

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def open(self, url):
        """Navigate to a URL."""
        self.driver.get(url)

    def find(self, locator):
        """Wait until element is present and return it."""
        return self.wait.until(EC.presence_of_element_located(locator))

    def click(self, locator):
        """Wait until element is clickable, then click."""
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.click()

    def type_text(self, locator, text):
        """Clear the field, then type text."""
        element = self.find(locator)
        element.clear()
        element.send_keys(text)

    def get_text(self, locator):
        """Return visible text of an element."""
        return self.find(locator).text

    def is_visible(self, locator, timeout=5):
        """Return True if element becomes visible within timeout."""
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located(locator)
            )
            return True
        except Exception:
            return False

    def get_current_url(self):
        """Return current browser URL."""
        return self.driver.current_url