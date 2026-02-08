# Task Service Backend

Backend API для управления задачами.

## Стек
- Python
- FastAPI
- PostgreSQL
- SQLAlchemy
- Pydantic

## Функционал
- Создание задач
- Получение списка задач
- Фильтрация по статусу
- Обновление задач
- Удаление задач

## Запуск
1. Создать БД PostgreSQL `tasks_db`
2. Установить зависимости:
   pip install -r requirements.txt
3. Запустить сервер:
   uvicorn app.main:app --reload
