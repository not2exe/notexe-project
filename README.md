# FastAPI Microservices Project

Проект содержит два микросервиса на базе FastAPI:
- **TODO-сервис**: CRUD-операции для управления задачами
- **Сервис сокращения URL**: Создание коротких ссылок с редиректом и статистикой

## Структура проекта

```
.
├── todo_app/                    # TODO-сервис
│   ├── main.py                  # Точка входа с эндпоинтами
│   ├── requirements.txt
│   ├── Dockerfile
│   ├── configuration/           # Конфигурация приложения
│   │   ├── app_configuration.py    # Настройка FastAPI app и lifespan
│   │   └── database_configuration.py # Подключение к БД и инициализация
│   └── models/                  # Модели данных
│       ├── __init__.py
│       ├── TodoItem.py
│       ├── TodoItemResponse.py
│       └── TodoItemUpdate.py
├── shorturl_app/                # Сервис сокращения URL
│   ├── main.py                  # Точка входа с эндпоинтами
│   ├── requirements.txt
│   ├── Dockerfile
│   ├── configuration/           # Конфигурация приложения
│   │   ├── app_configuration.py    # Настройка FastAPI app и lifespan
│   │   └── database_configuration.py # Подключение к БД и инициализация
│   └── models/                  # Модели данных
│       ├── __init__.py
│       ├── ShortenRequest.py
│       ├── ShortenResponse.py
│       └── StatsResponse.py
└── README.md
```

## Требования

- Docker
- Python 3.11+ (для локального запуска)

## Локальный запуск

### TODO-сервис

1. Перейдите в директорию сервиса:
```bash
cd todo_app
```

2. Установите зависимости:
```bash
pip install -r requirements.txt
```

3. Запустите сервис:
```bash
uvicorn main:app --reload --port 8000
```

Сервис будет доступен по адресу: http://localhost:8000
Документация API: http://localhost:8000/docs

### Сервис сокращения URL

1. Перейдите в директорию сервиса:
```bash
cd shorturl_app
```

2. Установите зависимости:
```bash
pip install -r requirements.txt
```

3. Запустите сервис:
```bash
uvicorn main:app --reload --port 8001
```

Сервис будет доступен по адресу: http://localhost:8001
Документация API: http://localhost:8001/docs

## Запуск через Docker

### Создание именованных томов

Сначала создайте именованные тома для хранения данных:

```bash
docker volume create todo_data
docker volume create shorturl_data
```

### Сборка образов

```bash
# Сборка образа TODO-сервиса
docker build -t todo-service:latest todo_app/

# Сборка образа сервиса сокращения URL
docker build -t shorturl-service:latest shorturl_app/
```

### Запуск контейнеров

```bash
# Запуск TODO-сервиса на порту 8000
docker run -d -p 8000:80 -v todo_data:/app/data todo-service:latest

# Запуск сервиса сокращения URL на порту 8001
docker run -d -p 8001:80 -v shorturl_data:/app/data shorturl-service:latest
```

### API Endpoints

TODO-сервис:
- API документация: http://localhost:8000/docs

Сервис сокращения URL:
- API документация: http://localhost:8001/docs
