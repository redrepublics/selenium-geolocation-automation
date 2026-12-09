from selenium.webdriver.common.by import By


class PageLocators:
    # Класс содержит локаторы элементов страницы авторизации.
    # Локатор помогает Selenium найти нужный элемент на странице.
    # Локатор поля для ввода логина
    geo_button = (By.CSS_SELECTOR, '#requestLocation')
    find_result = (By.CSS_SELECTOR, '#location')