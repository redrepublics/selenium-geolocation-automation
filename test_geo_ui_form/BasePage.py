from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:
    def __init__(self, driver, base_url):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        self.base_url = base_url

    def open_page(self):
        self.driver.get(self.base_url)

    def find_element(self, locator):
        return self.wait.until(
            EC.presence_of_element_located(locator)
        )