
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# - wait_element_present — ждёт появления элемента в DOM.
# - wait_element_visible — ждёт видимости элемента.
# - wait_element_clickable — ждёт, когда элемент станет кликабельным.
# - wait_text_changed — ждёт изменения текста.
class BaseWaits:

    def __init__(self, driver, timeout=15):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def wait_element_present(self, locator):
        return self.wait.until(
            EC.presence_of_element_located(locator)
        )

    def wait_element_visible(self, locator):
        return self.wait.until(
            EC.visibility_of_element_located(locator)
        )

    def wait_element_clickable(self, locator):
        return self.wait.until(
            EC.element_to_be_clickable(locator)
        )

    def wait_text_changed(self, locator, old_text):
        return self.wait.until(
            lambda driver: driver.find_element(
                *locator
            ).text != old_text
        )
