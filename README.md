# Автотесты для сервиса «Яндекс.Самокат»

Автотесты на Python + Selenium для проверки функциональности сервиса аренды самокатов.

## Структура проекта

```
Sprint_6/
├── pages/              # Page Object классы
│   ├── __init__.py
│   ├── base_page.py    # Базовый класс для всех страниц
│   ├── main_page.py    # Главная страница
│   └── order_page.py   # Страница оформления заказа
├── tests/              # Тесты
│   ├── __init__.py
│   ├── test_faq.py     # Тесты раздела FAQ
│   └── test_order.py   # Тесты оформления заказа
├── data/               # Тестовые данные и конфигурация
│   ├── __init__.py
│   ├── test_data.py    # Наборы данных для заказов и ответы FAQ
│   └── urls.py         # URL-адреса страниц
├── locators/           # Локаторы элементов
│   ├── __init__.py
│   ├── main_page_locators.py
│   └── order_page_locators.py
├── allure_results/     # Результаты Allure-отчётов
├── conftest.py         # Фикстуры pytest
├── requirements.txt    # Зависимости
└── README.md           # Этот файл
```

## Установка

1. Установите Python 3.8 или выше.

2. Установите зависимости:
```bash
pip install -r requirements.txt
```

3. Убедитесь, что у вас установлен Firefox и geckodriver:
```bash
brew install geckodriver  # для macOS
```

## Запуск тестов

Запустить все тесты:
```bash
pytest
```

Запустить тесты FAQ:
```bash
pytest tests/test_faq.py -v
```

Запустить тесты заказа:
```bash
pytest tests/test_order.py -v
```

## Allure Reports

Для генерации и просмотра отчётов Allure:

1. Установите Allure:
```bash
brew install allure  # для macOS
```

2. Запустите тесты с генерацией отчётов:
```bash
pytest --alluredir=allure_results
```

3. Откройте отчёт:
```bash
allure serve allure_results
```

## Описание тестов

### Тесты раздела FAQ (`test_faq.py`)
- `test_faq_question_1_expands` — проверка раскрытия первого вопроса
- `test_faq_question_2_expands` — проверка раскрытия второго вопроса
- `test_faq_question_3_expands` — проверка раскрытия третьего вопроса
- `test_faq_question_4_expands` — проверка раскрытия четвёртого вопроса
- `test_faq_question_5_expands` — проверка раскрытия пятого вопроса
- `test_faq_question_6_expands` — проверка раскрытия шестого вопроса
- `test_faq_question_7_expands` — проверка раскрытия седьмого вопроса
- `test_faq_question_8_expands` — проверка раскрытия восьмого вопроса

### Тесты заказа (`test_order.py`)
- `test_order_scooter_positive` — позитивный тест оформления заказа (2 набора данных)
- `test_order_scooter_from_bottom_button` — тест оформления заказа через кнопку внизу (2 набора данных)

## Тестовые данные

В проекте используются два набора данных для тестирования заказа:

**Набор 1:**
- Имя: Иван
- Фамилия: Петров
- Адрес: ул. Пушкина, д. 1
- Метро: Охотный ряд
- Телефон: +79991112233
- Дата: 15.05.2026
- Срок аренды: двое суток
- Цвет: чёрный

**Набор 2:**
- Имя: Анна
- Фамилия: Смирнова
- Адрес: ул. Ленина, д. 25
- Метро: Белорусская
- Телефон: +79994445566
- Дата: 20.05.2026
- Срок аренды: сутки
- Цвет: серый

## Технологии

- Python 3.8+
- Selenium WebDriver
- pytest
- Firefox
- geckodriver
