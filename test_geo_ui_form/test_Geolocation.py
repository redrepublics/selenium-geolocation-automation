# запуск теста с отчетом
# pytest old_test_text_box/test_one_page_text_box.py::test_box_tc_00_02_03_05 --alluredir=allure-results --clean-alluredir
# allure serve allure-results
# Если хочешь запускать тесты из PyCharm, добавь в Run → Edit Configurations → Additional Arguments:
# --alluredir=allure-results --clean-alluredir


import allure
import pytest
import requests
from PageLocators import PageLocators
from DataPage import DataPage


@pytest.fixture(scope='class')
def coordinates_storage(request):
    request.config.ui_coordinates = None


@pytest.mark.regression
class TestGeolocation:

    @allure.feature('Тестирование страницы геолокации')
    @allure.story('Получение координат')
    @allure.title('Проверка получения координат')
    @pytest.mark.regression
    @pytest.mark.smoke
    def test_geolocation_page_is_opened(self, login_page, coordinates_storage, request):
        with allure.step('Находим кнопку и нажимаем на неё.'):
            find_button = login_page.find_element(PageLocators.geo_button)
            find_button.click()
        with allure.step('Ждём появления ожидаемых координат.'):
            login_page.waits.wait_text_changed(PageLocators.find_result,'Requesting...' )
        with allure.step('Получаем результат. Собираем результат для следующего теста.'):
            find_result = login_page.find_element(PageLocators.find_result).text
            request.config.ui_coordinates = find_result
        with allure.step('Проверяем координаты.'):
            assert find_result == DataPage.geo_result, "Координаты не совпадают"

    @allure.feature('Тестирование API геолокации')
    @allure.story('Получение и сравнение координат')
    @allure.title('Проверка получения координат API и сравнение с UI')
    @pytest.mark.regression
    @pytest.mark.usefixtures('coordinates_storage')
    def test_ip_geolocation(self, api_url, request):

        with allure.step('Отправляем GET-запрос к API геолокации'):
            response = requests.get(api_url)
        with allure.step('Проверяем успешный HTTP-статус ответа'):
            assert response.status_code == 200, f'Ожидался статус 200, получен {response.status_code}'
        with allure.step('Получаем JSON-ответ от API'):
            data = response.json()
        with allure.step('Извлекаем координаты из ответа API'):
            api_coordinates = f"{data['latitude']:.6f}, {data['longitude']:.6f}"
        with allure.step('Получаем координаты, сохранённые UI-тестом'):
            ui_coordinates = getattr(request.config, 'ui_coordinates', None)
        with allure.step('Проверяем, что UI-тест сохранил координаты'):
            assert ui_coordinates is not None, 'UI-тест не сохранил координаты'
        with allure.step('Сравниваем координаты UI и API'):
            assert ui_coordinates != api_coordinates, f'Ожидалось различие координат, 'f'но UI ({ui_coordinates}) и API ({api_coordinates}) совпали'

    @allure.feature('Временно отключён: проверка API')
    @pytest.mark.skip(reason="Временно отключён: проверка API")
    @pytest.mark.regression
    def test_fail_api(self, api_url, request):
        response = requests.get(api_url)
        result_status = response.status_code
        assert result_status != 200

    @allure.feature('Временно отключён: проверка API')
    @pytest.mark.xfail(
        reason="API возвращает HTTP 200 вместо ожидаемого негативного ответа",
        strict=True
    )
    @pytest.mark.regression
    def test_fail_api2(self, api_url, request):
        response = requests.get(api_url)
        result_status = response.status_code
        assert result_status != 201