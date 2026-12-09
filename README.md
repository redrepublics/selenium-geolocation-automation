# Selenium Geolocation Automation

Учебный проект по автоматизации UI- и API-тестирования функциональности геолокации с использованием Python, Selenium WebDriver, Pytest и Requests.

## 🛠 Tech Stack

<p align="left">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python"/>
  <img src="https://img.shields.io/badge/Selenium-43B02A?style=for-the-badge&logo=selenium&logoColor=white" alt="Selenium"/>
  <img src="https://img.shields.io/badge/Pytest-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white" alt="Pytest"/>
  <img src="https://img.shields.io/badge/Requests-2CA5E0?style=for-the-badge&logo=python&logoColor=white" alt="Requests"/>
  <img src="https://img.shields.io/badge/Allure-FF6A00?style=for-the-badge&logo=allure&logoColor=white" alt="Allure"/>
  <img src="https://img.shields.io/badge/Chrome-4285F4?style=for-the-badge&logo=googlechrome&logoColor=white" alt="Chrome"/>
  <img src="https://img.shields.io/badge/Page_Object_Model-6A5ACD?style=for-the-badge" alt="Page Object Model"/>
  <img src="https://img.shields.io/badge/Git-F05032?style=for-the-badge&logo=git&logoColor=white" alt="Git"/>
</p>

## 📌 О проекте

Проект предназначен для практики автоматизации тестирования веб-приложений, изучения Selenium WebDriver, Pytest и API-тестирования.

В рамках проекта проверяется работа функциональности геолокации двумя способами:

- **UI-тестирование** — получение координат через браузер с использованием Selenium WebDriver.
- **API-тестирование** — получение информации о местоположении по IP-адресу с помощью сервиса ipwho.is.

Также реализовано сравнение координат, полученных из UI и API.

**Тестируемая страница:** https://uitestingplayground.com/geolocation

**API:** https://ipwho.is/

## 🏗 Архитектура проекта

В проекте используется подход Page Object Model (POM) для разделения логики взаимодействия с браузером, локаторов и тестовых сценариев.

Основные компоненты:

- **BasePage.py** — базовый класс для работы с браузером и веб-элементами.
- **BaseWaits.py** — методы явных ожиданий Selenium.
- **PageLocators.py** — хранение локаторов веб-элементов.
- **DataPage.py** — хранение тестовых данных и ожидаемых результатов.
- **conftest.py** — фикстуры Pytest для подготовки тестового окружения.
- **TestGeolocation.py** — UI- и API-тесты функциональности геолокации.
- **pytest.ini** — конфигурация Pytest и регистрация пользовательских маркеров.
- **requirements.txt** — список зависимостей проекта.

## 🚀 Реализованные возможности

**UI Automation:**

- Запуск и управление браузером Chrome через Selenium WebDriver.
- Настройка разрешений браузера на использование геолокации.
- Управление разрешениями через Chrome DevTools Protocol (CDP).
- Эмуляция тестовых координат местоположения.
- Поиск элементов страницы с помощью CSS-локаторов.
- Взаимодействие с элементами веб-страницы.
- Использование явных ожиданий Selenium.
- Проверка отображения полученных координат.

**API Testing:**

- Отправка GET-запросов с помощью библиотеки Requests.
- Получение и обработка JSON-ответов.
- Проверка HTTP-статуса ответа.
- Проверка успешности API-запроса.
- Проверка данных о стране и городе.
- Проверка типов значений широты и долготы.
- Сравнение координат, полученных через UI и API.

**Pytest:**

- Использование фикстур для подготовки тестового окружения.
- Группировка тестов с помощью маркеров.
- Использование маркеров `regression`, `smoke` и `e2e`.
- Хранение общих данных тестового запуска через `request.config`.

**Allure Reporting:**

- Добавление Feature и Story.
- Настройка названий тестов через Title.
- Разделение тестов на отдельные Allure Steps.
- Формирование подробных отчётов о прохождении тестов.

## 📂 Структура проекта

```text
selenium-geolocation-automation/
│
├── test_geo_ui_form/
│   └── TestGeolocation.py
│
├── conftest.py
├── BasePage.py
├── BaseWaits.py
├── PageLocators.py
├── DataPage.py
│
├── pytest.ini
├── requirements.txt
├── .gitignore
└── README.md
```

## ⚙️ Установка и запуск

### 1. Клонирование репозитория

```bash
git clone https://github.com/redrepublics/selenium-geolocation-automation.git

cd selenium-geolocation-automation
```

### 2. Создание виртуального окружения

```bash
python -m venv .venv
```

Активация в Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Установка зависимостей

```bash
pip install -r requirements.txt
```

### 4. Запуск тестов

Запуск всех тестов:

```bash
pytest -v
```

Запуск регрессионных тестов:

```bash
pytest -m regression -v
```

Запуск Smoke-тестов:

```bash
pytest -m smoke -v
```

Запуск E2E-тестов:

```bash
pytest -m e2e -v
```

## 📊 Allure Report

Для формирования отчёта необходимо зап