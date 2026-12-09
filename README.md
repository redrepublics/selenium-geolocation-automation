# Selenium Geolocation Tests

Учебный проект по автоматизации UI-тестирования веб-страницы геолокации с использованием Python, Selenium WebDriver и Pytest.

# Selenium Geolocation Tests

Учебный проект по автоматизации UI-тестирования веб-страницы геолокации с использованием Python, Selenium WebDriver и Pytest.

## 🛠 Tech Stack

\<p align="left">   \<img src="[https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white](https://img.shields.io/badge/Python-3776AB?style=for-the-badge\&logo=python\&logoColor=white)" alt="Python"/>   \<img src="[https://img.shields.io/badge/Selenium-43B02A?style=for-the-badge&logo=selenium&logoColor=white](https://img.shields.io/badge/Selenium-43B02A?style=for-the-badge\&logo=selenium\&logoColor=white)" alt="Selenium"/>   \<img src="[https://img.shields.io/badge/Pytest-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white](https://img.shields.io/badge/Pytest-0A9EDC?style=for-the-badge\&logo=pytest\&logoColor=white)" alt="Pytest"/>   \<img src="[https://img.shields.io/badge/Page_Object_Model-6A5ACD?style=for-the-badge](https://img.shields.io/badge/Page_Object_Model-6A5ACD?style=for-the-badge)" alt="Page Object Model"/>   \<img src="[https://img.shields.io/badge/Chrome-4285F4?style=for-the-badge&logo=googlechrome&logoColor=white](https://img.shields.io/badge/Chrome-4285F4?style=for-the-badge\&logo=googlechrome\&logoColor=white)" alt="Chrome"/>   \<img src="[https://img.shields.io/badge/Allure-FF6A00?style=for-the-badge&logo=allure&logoColor=white](https://img.shields.io/badge/Allure-FF6A00?style=for-the-badge\&logo=allure\&logoColor=white)" alt="Allure"/> \</p>

## 📌 О проекте

Проект предназначен для практики автоматизации браузерных тестов и изучения работы с геолокацией в Selenium.

В рамках проекта проверяется взаимодействие с браузерным API геолокации, обработка разрешений на доступ к местоположению и получение координат.

**Тестируемый сайт:** [https://uitestingplayground.com/geolocation](https://uitestingplayground.com/geolocation)

## 🏗 Архитектура проекта

В проекте используются отдельные компоненты для организации тестового кода с элементами подхода Page Object Model (POM):

- **BasePage** — базовый класс для работы с браузером и веб-элементами.
- **PageLocators** — отдельный модуль для хранения локаторов элементов страницы.
- **conftest.py** — фикстуры Pytest для инициализации браузера и подготовки тестового окружения.
- **TestGeolocation.py** — тестовые сценарии проверки функциональности геолокации.

## 🚀 Реализованные возможности

- Запуск и управление браузером Chrome через Selenium WebDriver.
- Настройка разрешений браузера на использование геолокации.
- Управление разрешениями через Chrome DevTools Protocol (CDP).
- Настройка тестовых координат местоположения.
- Поиск элементов веб-страницы с помощью CSS-локаторов.
- Взаимодействие с элементами страницы.
- Использование фикстур Pytest для подготовки и завершения тестового окружения.
- Разделение базовой логики работы с браузером, локаторов и тестовых сценариев.

## 📂 Структура проекта

```text
.
├── conftest.py
├── BasePage.py
├── PageLocators.py
├── DataPage.py
├── TestGeolocation.py
├── requirements.txt
└── README.md
```

## ⚙️ Установка и запуск

### 1. Клонирование репозитория

```bash
git clone <repository-url>
cd <project-folder>
```

### 2. Создание виртуального окружения

```bash
python -m venv .venv
```

Активация в Windows:

```bash
.venv\Scripts\activate
```

### 3. Установка зависимостей

```bash
pip install -r requirements.txt
```

### 4. Запуск тестов

```bash
pytest -v
```

### 5. Формирование Allure-отчёта

```bash
pytest --alluredir=allure-results
```

Просмотр отчёта:

```bash
allure serve allure-results
```

## 🎯 Цель проекта

Закрепление практических навыков Python, Selenium WebDriver и Pytest, изучение паттерна Page Object Model, автоматизации браузерных разрешений и тестирования функциональности геолокации.

---

**Статус:** проект находится в разработке и будет дополняться новыми автотестами.


## 📌 О проекте

Проект предназначен для практики автоматизации браузерных тестов и изучения работы с геолокацией в Selenium.

В рамках проекта проверяется взаимодействие с браузерным API геолокации, обработка разрешений на доступ к местоположению и получение координат.

**Тестируемый сайт:** [https://uitestingplayground.com/geolocation](https://uitestingplayground.com/geolocation)

## 🏗 Архитектура проекта

В проекте используются отдельные компоненты для организации тестового кода с элементами подхода Page Object Model (POM):

- **BasePage** — базовый класс для работы с браузером и веб-элементами.
- **PageLocators** — отдельный модуль для хранения локаторов элементов страницы.
- **conftest.py** — фикстуры Pytest для инициализации браузера и подготовки тестового окружения.
- **TestGeolocation.py** — тестовые сценарии проверки функциональности геолокации.

## 🚀 Реализованные возможности

- Запуск и управление браузером Chrome через Selenium WebDriver.
- Настройка разрешений браузера на использование геолокации.
- Управление разрешениями через Chrome DevTools Protocol (CDP).
- Настройка тестовых координат местоположения.
- Поиск элементов веб-страницы с помощью CSS-локаторов.
- Взаимодействие с элементами страницы.
- Использование фикстур Pytest для подготовки и завершения тестового окружения.
- Разделение базовой логики работы с браузером, локаторов и тестовых сценариев.

## 📂 Структура проекта

```text
.
├── conftest.py
├── BasePage.py
├── PageLocators.py
├── DataPage.py
├── TestGeolocation.py
├── requirements.txt
└── README.md
```

## ⚙️ Установка и запуск

### 1. Клонирование репозитория

```bash
git clone <repository-url>
cd <project-folder>
```

### 2. Создание виртуального окружения

```bash
python -m venv .venv
```

Активация в Windows:

```bash
.venv\Scripts\activate
```

### 3. Установка зависимостей

```bash
pip install -r requirements.txt
```

### 4. Запуск тестов

```bash
pytest -v
```

### 5. Формирование Allure-отчёта

```bash
pytest --alluredir=allure-results
```

Просмотр отчёта:

```bash
allure serve allure-results
```

## 🎯 Цель проекта

Закрепление практических навыков Python, Selenium WebDriver и Pytest, изучение паттерна Page Object Model, автоматизации браузерных разрешений и тестирования функциональности геолокации.

---

**Статус:** проект находится в разработке и будет дополняться новыми автотестами.
