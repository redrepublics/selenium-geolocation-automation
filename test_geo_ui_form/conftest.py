import pytest
from selenium import webdriver
from BasePage import BasePage

from selenium.webdriver.chrome.options import Options



@pytest.fixture
def base_url():
    return 'https://uitestingplayground.com/geolocation'


@pytest.fixture
def start_get(base_url):
    options = Options()
    options.add_experimental_option(
        "prefs",
        {
            "profile.default_content_setting_values.geolocation": 1
        }
    )
    # - 1 — разрешить геолокацию.
    # - 2 — заблокировать геолокацию.
    # - 0 — использовать настройки браузера по молчанию.
    driver = webdriver.Chrome(options=options)
    driver.get(base_url)
    yield driver
    driver.quit()


@pytest.fixture
def login_page(start_get, base_url):
    # Создаём объект страницы авторизации (Page Object),
    # передавая ему WebDriver и URL страницы
    return BasePage(start_get, base_url)
