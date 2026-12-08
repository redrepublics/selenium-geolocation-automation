import pytest
from selenium import webdriver
from BasePage import BasePage


@pytest.fixture(scope='function')
def base_url():
    # Возвращаем URL страницы авторизации,
    # чтобы использовать его в других фикстурах и тестах
    return 'https://uitestingplayground.com/geolocation'