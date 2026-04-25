# Order Service

Микросервис управления заказами интернет-магазина «Светолюкс». FastAPI + PostgreSQL.
Для создания заказа обращается к Product Service по HTTP, валидирует наличие на
складе, делает снэпшот цены и названия, после чего уменьшает остатки.

## Эндпоинты

База: `http://localhost:3002/api`

| Метод | Путь | Назначение |
| --- | --- | --- |
| POST | `/orders` | Создать заказ (201). Снэпшотит товары и уменьшает stock |
| GET | `/orders/{id}` | Заказ с items (404 если нет) |
| GET | `/orders` | Все заказы; `?status=new\|processing\|shipped\|completed\|cancelled` — фильтр |
| PATCH | `/orders/{id}/status` | Обновить статус заказа |

Swagger UI: `http://localhost:3002/docs`.

## Запуск через docker-compose

См. `docker-compose.yml` в корне проекта.

## Локальный запуск

```bash
cp .env.example .env
pip install .
uvicorn app.main:app --port 3002 --reload
```

`PRODUCT_SERVICE_URL` должен указывать на работающий Product Service.
