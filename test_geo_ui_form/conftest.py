
import pytest
from selenium import webdriver

from BasePage import BasePage
from DataPage import DataPage


# Базовый адрес тестируемой страницы.
@pytest.fixture
def base_url():
    return 'https://uitestingplayground.com/geolocation'
@pytest.fixture
def api_url():
    return 'https://ipwho.is/'


# Создаём браузер, настраиваем геолокацию и открываем страницу.
@pytest.fixture
def start_get(base_url):

    # Настройки Chrome.
    options = webdriver.ChromeOptions()

    # Создаём экземпляр браузера.
    driver = webdriver.Chrome(options=options)

    # Разрешаем сайту использовать геолокацию.
    driver.execute_cdp_cmd(
        "Browser.grantPermissions",
        {
            "origin": "https://uitestingplayground.com",
            "permissions": ["geolocation"]
        }
    )

    # Получаем тестовые координаты из DataPage.py.
    latitude, longitude = map(
        float,
        DataPage.geo_result.split(', ')
    )

    # Передаём тестовые координаты браузеру.
    driver.execute_cdp_cmd(
        "Emulation.setGeolocationOverride",
        {
            "latitude": latitude,
            "longitude": longitude,
            "accuracy": 100
        }
    )

    # Открываем тестируемую страницу.
    driver.get(base_url)

    # Передаём браузер тесту.
    yield driver

    # Закрываем браузер после завершения теста.
    driver.quit()


# Создаём объект BasePage для работы со страницей.
@pytest.fixture
def login_page(start_get, base_url):
    return BasePage(start_get, base_url)
