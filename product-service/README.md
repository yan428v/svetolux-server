# Product Service

Микросервис каталога товаров интернет-магазина «Светолюкс». FastAPI + PostgreSQL.

## Эндпоинты

База: `http://localhost:3001/api`

| Метод | Путь | Назначение |
| --- | --- | --- |
| GET | `/categories` | Список категорий |
| GET | `/products` | Список товаров; `?category=<id>` — фильтр по категории |
| GET | `/products/{id}` | Один товар (404 если нет) |
| POST | `/products` | Создать товар (201) |
| PUT | `/products/{id}` | Обновить товар (любые поля) |
| DELETE | `/products/{id}` | Удалить товар (204) |

Swagger UI: `http://localhost:3001/docs`.

## Запуск через docker-compose

См. `docker-compose.yml` в корне проекта. После старта БД автоматически
наполняется 3 категориями и 20 товарами.

## Локальный запуск

```bash
cp .env.example .env
pip install .
uvicorn app.main:app --port 3001 --reload
```
