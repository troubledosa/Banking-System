# Banking System

Full-stack pet-проект банковской системы на Python с REST API, PostgreSQL, Docker и веб-интерфейсом.

## Возможностиg

* создание пользователей;
* создание банковских счетов;
* получение информации о счёте;
* просмотр истории транзакций;
* пополнение счёта;
* снятие средств;
* перевод средств между счетами;
* автоматическая проверка входных данных;
* обработка ошибок и откат транзакций;
* логирование операций;
* веб-интерфейс для работы с API.

## Стек

### Backend

* Python 3.13
* FastAPI
* SQLAlchemy
* Pydantic
* PostgreSQL
* pytest

### Frontend

* HTML
* CSS
* JavaScript
* Fetch API

### Infrastructure

* Docker
* Docker Compose

## Архитектура

Проект использует разделение на несколько слоёв:

```text
Frontend
   ↓
FastAPI
   ↓
Services
   ↓
Repositories
   ↓
SQLAlchemy
   ↓
PostgreSQL
```

### Основные директории

```text
app/
├── models/          # SQLAlchemy models
├── repositories/    # Работа с базой данных
├── schemas/         # Pydantic schemas
├── services/        # Бизнес-логика
├── database.py      # Подключение к БД
├── dependencies.py  # FastAPI dependencies
├── logging_config.py
└── main.py          # API endpoints

frontend/
├── index.html
├── script.js
└── style.css

tests/
├── test_account.py
├── test_account_service.py
├── test_bank.py
├── test_credit_account.py
└── test_saving_accounts.py

Dockerfile
docker-compose.yml
requirements.txt
.env.example
```

## API

### Users

```text
POST /users
GET  /users/{user_id}
GET  /users/{user_id}/accounts
```

### Accounts

```text
POST /accounts
GET  /accounts/{account_id}
GET  /accounts/{account_id}/transactions
POST /accounts/{account_id}/deposit
POST /accounts/{account_id}/withdraw
```

### Transfers

```text
POST /transfers
```

Полная документация API доступна через Swagger:

```text
http://127.0.0.1:8000/docs
```

## Запуск через Docker

### 1. Клонировать репозиторий

```bash
git clone <repository-url>
cd banking-system
```

### 2. Создать `.env`

Создайте файл `.env` в корне проекта:

```env
POSTGRES_USER=banking_user
POSTGRES_PASSWORD=banking_password
POSTGRES_DB=banking
```

Пример переменных находится в `.env.example`.

### 3. Запустить приложение

```bash
docker compose up --build
```

После запуска:

```text
Frontend:
http://127.0.0.1:8000/

Swagger:
http://127.0.0.1:8000/docs
```

Чтобы запустить контейнеры в фоне:

```bash
docker compose up --build -d
```

Остановить контейнеры:

```bash
docker compose down
```

## Тестирование

Проект содержит автоматические тесты для проверки моделей и бизнес-логики.

Запуск тестов локально:

```bash
pytest
```

Текущий набор тестов проходит полностью:

```text
29 passed
```

В тестах также используется mock-объект для проверки обработки ошибок и `rollback()` при неудачном переводе.

## Транзакционность

Перевод между счетами выполняется как единая транзакция:

```text
Update sender
      ↓
Update receiver
      ↓
Create withdraw transaction
      ↓
Create deposit transaction
      ↓
commit()
```

При возникновении ошибки:

```text
Exception
   ↓
rollback()
   ↓
raise
```

Это позволяет отменить неподтверждённые изменения и не оставлять перевод в промежуточном состоянии.

## Логирование

Приложение использует стандартный Python `logging`.

Логи выводятся:

* в консоль;
* в файл `logs/app.log`.

Используемые уровни:

```text
INFO
WARNING
ERROR
```

Примеры событий:

```text
User created
Deposit completed
Withdraw completed
Transfer completed
Insufficient funds
Transfer failed
```

## Frontend

Веб-интерфейс реализован без дополнительных frontend-фреймворков.

Используются:

* HTML для структуры;
* CSS для оформления;
* JavaScript для взаимодействия с API.

Frontend позволяет:

* находить счета;
* просматривать баланс;
* просматривать историю операций;
* выполнять депозит;
* выполнять снятие средств;
* выполнять переводы;
* создавать пользователей;
* искать пользователей;
* просматривать счета пользователя;
* создавать банковские счета.

## Переменные окружения

Конфиденциальные настройки хранятся в `.env` и не добавляются в Git.

Для проекта используется `.env.example`:

```env
POSTGRES_USER=banking_user
POSTGRES_PASSWORD=change_me
POSTGRES_DB=banking
```

## Статус проекта

Проект завершён как учебное full-stack приложение и используется для практики:

* Python;
* ООП;
* SQL;
* FastAPI;
* SQLAlchemy;
* REST API;
* тестирования;
* Docker;
* PostgreSQL;
* HTML/CSS/JavaScript.
