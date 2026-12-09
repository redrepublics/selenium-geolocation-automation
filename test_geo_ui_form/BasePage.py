from selenium.webdriver.support.ui import WebDriverWait
from BaseWaits import BaseWaits


class BasePage:

    def __init__(self, driver, base_url):
        self.driver = driver
        self.base_url = base_url
        self.waits = BaseWaits(driver, timeout=15)

    def open_page(self):
        self.driver.get(self.base_url)

    def find_element(self, locator):
        return self.waits.wait_element_present(locator)

    def click_element(self, locator):
        element = self.waits.wait_element_clickable(locator)
        element.click()
        return element
