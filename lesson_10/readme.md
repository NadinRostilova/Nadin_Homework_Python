# Руководство по работе с проектом автоматизации тестирования

## Описание проекта

Проект содержит автоматизированные тесты для двух веб‑приложений:
- интернет‑магазин (SauceDemo) — проверка авторизации, корзины, оформления заказа;
- калькулятор — проверка арифметических операций.

**Используемые инструменты:**
- Python 3.8+
- Selenium 4.15.0 — взаимодействие с браузером;
- pytest 7.4.3 — запуск и организация тестов;
- Allure 2.13.2 — генерация детализированных отчётов.

## Структура проекта
project_root/
├── pages/ # Классы страниц (Page Object Model)
│ ├── login_page.py
│ ├── inventory_page.py
│ ├── cart_page.py
│ ├── checkout_page.py
│ └── calculator_page.py
├── tests/ # Тестовые сценарии
│ ├── test_shop.py # Тесты магазина
│ └── test_calculator.py # Тесты калькулятора
├── requirements.txt # Список зависимостей
├── README.md # Это руководство
└── allure-results/ # Временные файлы отчёта (не пушить!)

## Подготовка к работе

### 1. Установка Python и создание виртуального окружения

1. Установите **Python 3.8+** (если ещё не установлен).
2. Создайте виртуальное окружение:

   **Linux/macOS:**
   ```bash
   python -m venv venv
   source venv/bin/activate

**Windows:**
python -m venv venv
venv\Scripts\activate  

### 2. Установка зависимостей###
Выполните в корневой папке проекта:

bash
pip install -r requirements.txt

### 3. Настройка драйвера браузера
Установите Firefox.

Скачайте geckodriver.exe подходящей версии.

Поместите файл в удобную папку (например, C:\Users\<ваш_пользователь>\Downloads\geckodriver\).

Убедитесь, что путь к драйверу указан корректно в коде тестов.

 ### Запуск тестов### 
 Варианты запуска
***Тесты интернет‑магазина:***
bash
pytest --alluredir=./allure-results -v tests/test_shop.py

***Тесты калькулятора:***
bash
pytest --alluredir=./allure-results -v tests/test_calculator.py

***Все тесты проекта:***
bash
pytest --alluredir=./allure-results -v

Параметры команды
--alluredir=./allure-results — папка для временных файлов отчёта;

-v — подробный вывод в консоль.

Просмотр отчёта Allure
Сгенерируйте отчёт:

bash
allure serve ./allure-results

***Отчёт автоматически откроется в браузере по адресу http://localhost:<порт>.***

### В интерфейсе доступны вкладки:###

Features — группы тестов по функциональности;

Stories — сценарии внутри групп;

Steps — пошаговая детализация каждого теста;

Attachments — скриншоты и логи;

Timeline — хронология выполнения.

### Полезные команды###

*** Запуск конкретного теста:***

bash
pytest --alluredir=./allure-results -v tests/test_shop.py::test_shop_checkout
pytest --alluredir=./allure-results -v tests/test_calculator.py::test_addition

***Просмотр списка доступных тестов:***

bash
pytest --collect-only

***Очистка временных файлов (Linux/macOS):***

bash
rm -rf allure-results/

***Очистка временных файлов (Windows):***

cmd
rmdir /s /q allure-results

### Устранение распространённых проблем
1. Ошибка: «geckodriver не найден»

Решение: укажите полный путь к geckodriver.exe в коде или добавьте его в переменную PATH.

2. Тесты падают на шаге авторизации

Проверьте корректность логина/пароля (standard_user / secret_sauce).

Убедитесь, что сайт доступен (https://www.saucedemo.com/).

3. Отчёт Allure не открывается

Установите Allure: pip install allure-pytest.

Перезапустите команду allure serve.

4. Тесты калькулятора не находят элементы

Убедитесь, что страница калькулятора корректно загружается.

Проверьте локаторы элементов в calculator_page.py (возможно, изменились классы/ID).

***Контакты***
По вопросам настройки или доработки проекта обращайтесь:

Email: [nadinrostilova@mail.ru]

Telegram: [@nadinrostiliva]


