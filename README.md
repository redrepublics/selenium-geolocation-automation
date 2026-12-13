# Selenium Geolocation Automation

Проект автоматизированного UI- и API-тестирования функциональности геолокации на Python с использованием Selenium WebDriver, Pytest и Requests.

Основная задача проекта — проверить получение координат через браузер и API, сопоставить результаты и продемонстрировать подходы к организации автоматизированного тестирования.

---

## Технологический стек

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![Pytest](https://img.shields.io/badge/Pytest-0A9EDC?logo=pytest&logoColor=white)
![Selenium](https://img.shields.io/badge/Selenium-43B02A?logo=selenium&logoColor=white)
![Requests](https://img.shields.io/badge/Requests-2C5BB4?logo=python&logoColor=white)
![Allure](https://img.shields.io/badge/Allure-FF6A00?logo=allure&logoColor=white)
![Chrome](https://img.shields.io/badge/Chrome-4285F4?logo=googlechrome&logoColor=white)

---

## Возможности проекта

В проекте реализованы следующие направления тестирования:

| Направление | Возможности |
|---|---|
| **UI Automation** | Получение координат через браузер, взаимодействие с элементами страницы, ожидание результатов |
| **API Testing** | GET-запросы, обработка JSON, проверка HTTP-статусов |
| **UI / API Comparison** | Сравнение координат, полученных через браузер и API |
| **Pytest** | Фикстуры, пользовательские маркеры, управление пропуском и ожидаемым падением тестов |
| **Allure Reporting** | Feature, Story, Title, Steps, формирование отчётов |

### UI Automation

- Запуск и управление браузером Chrome через Selenium WebDriver.
- Настройка разрешений браузера для работы с геолокацией.
- Управление параметрами геолокации через Chrome DevTools Protocol (CDP).
- Эмуляция тестовых координат.
- Поиск и взаимодействие с элементами веб-страницы.
- Использование явных ожиданий Selenium.
- Проверка отображаемых координат.

### API Testing

- Отправка GET-запросов с помощью Requests.
- Получение и обработка JSON-ответов.
- Проверка HTTP-статуса ответа.
- Извлечение широты и долготы.
- Сравнение координат, полученных через UI и API.
- Проверка негативных сценариев API.

### Pytest

- Использование фикстур для подготовки тестового окружения.
- Группировка тестов с помощью маркеров `regression` и `smoke`.
- Хранение общих данных тестового запуска через `request.config`.
- Передача координат между UI- и API-тестами.
- Применение `skip` для временного отключения тестового сценария.
- Применение `xfail` для тестов с ожидаемым падением.
- Использование `strict=True` для контроля неожиданного успешного прохождения XFAIL-теста.

### Allure Reporting

- Добавление Feature и Story.
- Настройка названий тестов через Title.
- Разделение тестов на отдельные Steps.
- Формирование подробных отчётов о выполнении тестов.

---

## Структура проекта

```text
selenium-geolocation-automation/
│
├── test_geo_ui_form/
│   ├── test_Geolocation.py
│   ├── PageLocators.py
│   ├── DataPage.py
│   ├── BasePage.py
│   ├── BaseWaits.py
│   └── conftest.py
│
├── pytest.ini
├── requirements.txt
├── .gitignore
└── README.md
```

| Компонент | Назначение |
|---|---|
| `test_geo_ui_form/` | Тестовые сценарии и вспомогательные модули |
| `test_Geolocation.py` | UI- и API-тесты геолокации |
| `PageLocators.py` | Хранение локаторов веб-элементов |
| `DataPage.py` | Тестовые данные и ожидаемые результаты |
| `BasePage.py` | Базовая функциональность взаимодействия со страницей |
| `BaseWaits.py` | Методы явных ожиданий Selenium |
| `conftest.py` | Фикстуры и общая конфигурация Pytest |
| `pytest.ini` | Конфигурация Pytest и регистрация маркеров |
| `requirements.txt` | Зависимости проекта |

---

## Тестовые сценарии

В проекте реализованы UI- и API-проверки, а также негативные сценарии.

| Тест | Назначение |
|---|---|
| `test_geolocation_page_is_opened` | Получение координат через UI и проверка ожидаемого результата |
| `test_ip_geolocation` | Получение координат через API и сравнение с результатом UI |
| `test_fail_api` | Негативная проверка API, временно отключённая через `skip` |
| `test_fail_api2` | Негативная проверка API с использованием `xfail` |

### 1. UI-тестирование

Тест `test_geolocation_page_is_opened` проверяет получение координат через интерфейс веб-приложения.

Последовательность выполнения:

1. Поиск кнопки получения координат.
2. Нажатие на кнопку.
3. Ожидание изменения текста результата.
4. Получение координат со страницы.
5. Сохранение результата для последующего API-теста.
6. Сравнение фактических координат с ожидаемыми тестовыми данными.

### 2. API-тестирование

Тест `test_ip_geolocation` выполняет запрос к API-сервису определения местоположения по IP-адресу.

Последовательность выполнения:

1. Отправка GET-запроса.
2. Проверка HTTP-статуса `200`.
3. Получение JSON-ответа.
4. Извлечение широты и долготы.
5. Получение координат, сохранённых UI-тестом.
6. Сравнение результатов UI и API.

В текущей реализации проверяется, что координаты, полученные через браузер и API, различаются.

Это связано с тем, что браузерная геолокация и определение местоположения по IP используют разные механизмы.

### 3. Негативное API-тестирование

Для управления негативными сценариями используются механизмы Pytest `skip` и `xfail`.

**Пропуск теста — skip**

Тест `test_fail_api` временно исключён из выполнения:

```python
@pytest.mark.skip(reason="Временно отключён: проверка API")
@pytest.mark.regression
def test_fail_api(self, api_url, request):
    response = requests.get(api_url)
    result_status = response.status_code
    assert result_status != 200
```

Pytest отмечает данный сценарий статусом `SKIPPED`.

**Ожидаемое падение — xfail**

Тест `test_fail_api2` помечен как ожидаемо падающий:

```python
@pytest.mark.xfail(
    reason="API возвращает HTTP 200 вместо ожидаемого негативного ответа",
    strict=True
)
@pytest.mark.regression
def test_fail_api2(self, api_url, request):
    response = requests.get(api_url)
    result_status = response.status_code
    assert result_status != 201
```

Параметр `strict=True` позволяет контролировать неожиданный успешный результат: если XFAIL-тест проходит, Pytest отмечает его как `XPASS` и завершает выполнение с ошибкой.

---

## Передача данных между тестами

Для передачи координат из UI-теста в API-тест используется объект конфигурации Pytest `request.config`.

Инициализация хранилища:

```python
@pytest.fixture(scope='class')
def coordinates_storage(request):
    request.config.ui_coordinates = None
```

Сохранение координат в UI-тесте:

```python
request.config.ui_coordinates = find_result
```

Получение координат в API-тесте:

```python
ui_coordinates = getattr(request.config, 'ui_coordinates', None)
```

После получения данных выполняется проверка наличия координат и сравнение результатов.

Таким образом, UI-тест передаёт полученные данные API-тесту в рамках одного тестового запуска.

**Особенность реализации:** `test_ip_geolocation` зависит от предварительного выполнения UI-теста, поскольку именно UI-сценарий сохраняет координаты. При отдельном запуске API-теста без предварительного UI-теста координаты отсутствуют, и проверка завершится ошибкой.

---

## Установка и запуск

### 1. Клонирование репозитория

```bash
git clone https://github.com/redrepublics/selenium-geolocation-automation.git

cd selenium-geolocation-automation
```

### 2. Создание виртуального окружения

```bash
python -m venv .venv
```

### 3. Активация виртуального окружения

**Windows PowerShell**

```powershell
.\.venv\Scripts\Activate.ps1
```

**Linux / macOS**

```bash
source .venv/bin/activate
```

### 4. Установка зависимостей

```bash
pip install -r requirements.txt
```

---

## Запуск тестов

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

Запуск тестового файла:

```bash
pytest test_geo_ui_form/test_Geolocation.py -v
```

Запуск UI-теста:

```bash
pytest test_geo_ui_form/test_Geolocation.py::TestGeolocation::test_geolocation_page_is_opened -v
```

Запуск API-теста сравнения координат:

```bash
pytest test_geo_ui_form/test_Geolocation.py::TestGeolocation::test_ip_geolocation -v
```

Запуск негативного API-теста:

```bash
pytest test_geo_ui_form/test_Geolocation.py::TestGeolocation::test_fail_api -v
```

Запуск теста с ожидаемым падением:

```bash
pytest test_geo_ui_form/test_Geolocation.py::TestGeolocation::test_fail_api2 -v
```

Для корректного выполнения `test_ip_geolocation` необходимо предварительное выполнение UI-теста, сохраняющего координаты.

---

## Allure-отчёты

Запуск тестов с сохранением результатов и очисткой предыдущих данных:

```bash
pytest test_geo_ui_form/test_Geolocation.py --alluredir=allure-results --clean-alluredir
```

Формирование и открытие отчёта:

```bash
allure serve allure-results
```

### Запуск через PyCharm

Для формирования Allure-отчёта при запуске тестов через PyCharm необходимо добавить параметры в:

`Run → Edit Configurations → Additional Arguments`

```text
--alluredir=allure-results --clean-alluredir
```

Allure позволяет просматривать результаты выполнения тестов, последовательность шагов и подробности ошибок.

---

## Особенности тестирования геолокации

В проекте используются два независимых механизма определения местоположения.

### Browser Geolocation

Selenium управляет браузером, а Chrome DevTools Protocol позволяет работать с разрешениями и параметрами геолокации.

Это даёт возможность проверять поведение веб-приложения с заданными координатами.

### IP Geolocation

Сервис [ipwho.is](https://ipwho.is/) определяет приблизительное местоположение пользователя на основании публичного IP-адреса.

### Сравнение результатов

Координаты UI и API могут отличаться, поскольку получаются разными способами.

В проекте реализовано получение координат обоими способами и проверка различия результатов.

---

## Цель проекта

Продемонстрировать практические навыки автоматизации тестирования на Python:

- UI Automation с Selenium WebDriver.
- API Testing с Requests.
- Pytest и работа с фикстурами.
- Page Object Model.
- Явные ожидания Selenium.
- Chrome DevTools Protocol.
- Передача данных между тестами.
- Маркеры Pytest, `skip` и `xfail`.
- Allure Reporting.
- Организация и документирование автоматизированных тестов.

---

**UI Automation · API Testing · Geolocation · Python · Selenium · Pytest**