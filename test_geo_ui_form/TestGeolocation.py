import allure
from PageLocators import PageLocators
import time

class TestGeolocation:
    @allure.feature('Тестирование страницы геолокации')
    @allure.story('Заход и клик')
    @allure.title('Получение данных')
    def test_geolocation_page_is_opened(self,login_page):
        # print(login_page.driver.current_url)
        # print(login_page.driver.title)
        # print(login_page.driver.page_source)
        find_button = login_page.find_element(PageLocators.geo_button)
        find_button.click()
        time.sleep(15)
