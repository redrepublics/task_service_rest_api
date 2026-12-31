# 🚀 TaskFlow — API для управления задачами 


<p align="center">
  <img src="https://img.shields.io/badge/Python-3.11+-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python"/>
  <img src="https://img.shields.io/badge/FastAPI-Framework-009688?style=for-the-badge&logo=fastapi&logoColor=white" alt="FastAPI"/>
  <img src="https://img.shields.io/badge/SQLAlchemy-ORM-D71F00?style=for-the-badge&logo=sqlalchemy&logoColor=white" alt="SQLAlchemy"/>
  <img src="https://img.shields.io/badge/Pydantic-Validation-E92063?style=for-the-badge&logo=pydantic&logoColor=white" alt="Pydantic"/>
  <img src="https://img.shields.io/badge/Pytest-Testing-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white" alt="Pytest"/>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Database-SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white" alt="SQLite"/>
  <img src="https://img.shields.io/badge/Server-Uvicorn-4051B5?style=for-the-badge" alt="Uvicorn"/>
  <img src="https://img.shields.io/badge/Status-In%20Development-orange?style=for-the-badge" alt="In Development"/>
</p>

<p align="center">
  <b>Организуй задачи. Контролируй прогресс. Достигай результатов.</b>
</p>

---

## 📌 О проекте

**TaskFlow** — Backend API для управления личными задачами, разработанный на Python с использованием FastAPI.

Проект предоставляет REST API для создания, просмотра, редактирования и удаления задач, управления их статусами и приоритетами.

Цель проекта — создать практическое backend-приложение с надёжной работой с данными, понятной логикой и автоматизированным тестированием.

### 🎯 Основные цели

- Разработка RESTful API на Python.
- Реализация CRUD-операций.
- Валидация входящих данных.
- Управление статусами и приоритетами задач.
- Работа с базой данных через SQLAlchemy.
- Автоматизированное API-тестирование.
- Подготовка приложения к контейнеризации и CI/CD.

---

## ✨ Функциональность

### Реализовано / в текущей разработке

- [x] Начальная настройка FastAPI.
- [x] Базовая конфигурация приложения.
- [x] Интеграция SQLAlchemy.
- [x] Модель данных Task.
- [x] Pydantic-схемы запросов и ответов.
- [ ] Полноценные CRUD-операции.
- [ ] Управление статусами задач.
- [ ] Управление приоритетами.
- [ ] Фильтрация и поиск.
- [ ] Статистика выполнения задач.
- [ ] Автоматизированное API-тестирование.

### 🔮 Планы развития

- [ ] PostgreSQL.
- [ ] Alembic — миграции базы данных.
- [ ] Docker и Docker Compose.
- [ ] CI/CD pipeline.
- [ ] Аутентификация и авторизация.
- [ ] Логирование и мониторинг.

---

## 🛠 Технологический стек

<table>
  <tr>
    <td align="center" width="110">
      <img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/python/python-original.svg" width="45" alt="Python"/><br/>
      <b>Python</b>
    </td>
    <td align="center" width="110">
      <img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/fastapi/fastapi-original.svg" width="45" alt="FastAPI"/><br/>
      <b>FastAPI</b>
    </td>
    <td align="center" width="110">
      <img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/sqlalchemy/sqlalchemy-original.svg" width="45" alt="SQLAlchemy"/><br/>
      <b>SQLAlchemy</b>
    </td>
    <td align="center" width="110">
      <img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/sqlite/sqlite-original.svg" width="45" alt="SQLite"/><br/>
      <b>SQLite</b>
    </td>
    <td align="center" width="110">
      <img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/pytest/pytest-original.svg" width="45" alt="Pytest"/><br/>
      <b>Pytest</b>
    </td>
  </tr>
</table>

| Технология | Назначение |
|---|---|
| 🐍 Python | Основной язык разработки |
| ⚡ FastAPI | Создание REST API |
| 🗄️ SQLAlchemy | ORM для работы с базой данных |
| 📦 Pydantic | Валидация и сериализация данных |
| 💾 SQLite | База данных на начальном этапе |
| 🧪 Pytest | Автоматизированное тестирование |
| 🌐 HTTPX | HTTP-клиент для API-тестов |
| 🚀 Uvicorn | ASGI-сервер |
| 🐳 Docker | Контейнеризация — в планах |
| ⚙️ GitHub Actions | CI/CD — в планах |

---

## 📂 Структура проекта

```text
task_service_rest_api/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   └── schemas.py
│
├── tests/
│   └── test_tasks.py
│
├── requirements.txt
├── Dockerfile
├── README.md
└── .gitignore
```

---

## 📋 Модель данных Task

Каждая задача содержит следующие атрибуты:

| Поле | Тип | Описание |
|---|---|---|
| `id` | Integer | Уникальный идентификатор |
| `title` | String | Название задачи |
| `description` | String | Описание задачи |
| `status` | String | Текущий статус |
| `priority` | String | Приоритет задачи |
| `due_date` | DateTime | Срок выполнения |
| `created_at` | DateTime | Дата создания |
| `updated_at` | DateTime | Дата изменения |

### 📍 Статусы задач

| Статус | Описание |
|---|---|
| `TODO` | Ожидает выполнения |
| `IN_PROGRESS` | В процессе выполнения |
| `DONE` | Выполнена |

### 🚩 Приоритеты

| Приоритет | Описание |
|---|---|
| `LOW` | Низкий |
| `MEDIUM` | Средний |
| `HIGH` | Высокий |

---

## ⚙️ Установка и запуск

### 1. Клонирование репозитория

```bash
git clone https://github.com/redrepublics/task_service_rest_api.git
cd task_service_rest_api
```

### 2. Создание виртуального окружения

**Windows PowerShell:**

```powershell
python -m venv venv
venv\Scripts\activate
```

**Linux / macOS:**

```bash
python -m venv venv
source venv/bin/activate
```

### 3. Установка зависимостей

```bash
python -m pip install -r requirements.txt
```

### 4. Запуск приложения

```bash
python -m uvicorn app.main:app --reload
```

После запуска API будет доступен по адресу:

`http://127.0.0.1:8000`

---

## 📖 Документация API

Для взаимодействия с API используется встроенная документация FastAPI.

После запуска приложения доступны:

| Интерфейс | Адрес |
|---|---|
| 📘 Swagger UI | http://127.0.0.1:8000/docs |
| 📗 ReDoc | http://127.0.0.1:8000/redoc |
| ❤️ Health Check | http://127.0.0.1:8000/health |

### Планируемые API endpoints

| HTTP Method | Endpoint | Описание |
|---|---|---|
| `GET` | `/health` | Проверка доступности сервиса |
| `POST` | `/api/v1/tasks` | Создание задачи |
| `GET` | `/api/v1/tasks` | Получение списка задач |
| `GET` | `/api/v1/tasks/{id}` | Получение задачи по ID |
| `PATCH` | `/api/v1/tasks/{id}` | Частичное обновление задачи |
| `DELETE` | `/api/v1/tasks/{id}` | Удаление задачи |
| `GET` | `/api/v1/statistics` | Статистика задач |

> Примечание: таблица отражает целевой контракт API. Маршруты будут добавляться по мере реализации функциональности.

---

## 🧪 Автоматизированное тестирование

Для проверки функциональности приложения используется **Pytest**.

### Запуск тестов

```bash
python -m pytest -v
```

Запуск с подробным выводом:

```bash
python -m pytest -v -s
```

Формирование отчёта о покрытии (после установки `pytest-cov`):

```bash
python -m pytest --cov=app --cov-report=term-missing
```

### 🔍 Стратегия тестирования

- Позитивные и негативные API-сценарии.
- Проверка HTTP status codes.
- Валидация входящих запросов.
- Проверка структуры API-ответов.
- Тестирование операций с базой данных.
- Граничные значения.
- Обработка ошибок.
- Регрессионное тестирование.

---

## 🗺 Roadmap

| № | Этап | Статус |
|---|---|---|
| 01 | Начальная настройка FastAPI | 🟢 Выполнено |
| 02 | Модель Task и Pydantic-схемы | 🟢 Выполнено |
| 03 | CRUD API | 🟡 В разработке |
| 04 | Фильтрация и поиск | ⚪ Запланировано |
| 05 | Статистика задач | ⚪ Запланировано |
| 06 | Автоматизированное тестирование | ⚪ Запланировано |
| 07 | PostgreSQL и Alembic | ⚪ Запланировано |
| 08 | Docker и Docker Compose | ⚪ Запланировано |
| 09 | CI/CD | ⚪ Запланировано |
| 10 | Аутентификация и авторизация | ⚪ Запланировано |

---

## 💡 Принципы разработки

При создании TaskFlow придерживаемся следующих принципов:

- **Простота** — не усложнять архитектуру без необходимости.
- **Читаемость** — писать понятный и поддерживаемый код.
- **Надёжность** — валидировать данные и корректно обрабатывать ошибки.
- **Тестируемость** — учитывать автоматизацию на каждом этапе разработки.
- **Постепенное развитие** — добавлять функциональность небольшими проверяемыми итерациями.

---

## 👨‍💻 Автор

**TaskFlow** — самостоятельный проект по разработке Backend API на Python.

GitHub: [@redrepublics](https://github.com/redrepublics)

Репозиторий: [task_service_rest_api](https://github.com/redrepublics/task_service_rest_api)

---

<p align="center">
  <b>🚀 TaskFlow — от идеи до работающего продукта.</b>
</p>

<p align="center">
  ⭐ Если проект интересен, буду рад звезде на GitHub!
</p>