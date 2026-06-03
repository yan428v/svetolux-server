# Admin Service

Микросервис панели управления интернет-магазина «Светолюкс». FastAPI без БД.
Шлюз (BFF): проверяет логин/пароль менеджера, выдаёт JWT и проксирует управление
товарами и заказами в Product Service и Order Service по HTTP. Все эндпоинты, кроме
`/auth/login`, требуют заголовок `Authorization: Bearer <token>`.

## Эндпоинты

База: `http://localhost:3003/api`

| Метод | Путь | Назначение |
| --- | --- | --- |
| POST | `/auth/login` | Вход менеджера, возвращает JWT |
| GET | `/categories` | Список категорий (прокси Product Service) |
| GET | `/products` | Список товаров (прокси) |
| GET | `/products/{id}` | Товар по id |
| POST | `/products` | Создать товар |
| PUT | `/products/{id}` | Изменить товар |
| DELETE | `/products/{id}` | Удалить товар |
| GET | `/orders` | Список заказов; `?status=...` — фильтр |
| GET | `/orders/{id}` | Заказ по id |
| PATCH | `/orders/{id}/status` | Сменить статус заказа |

Swagger UI: `http://localhost:3003/docs`.

Дефолтные креды (из `.env`): `admin` / `admin123`.

## Запуск через docker-compose

См. `docker-compose.yml` в корне проекта.

## Локальный запуск

```bash
cp .env.example .env
pip install .
uvicorn app.main:app --port 3003 --reload
```

`PRODUCT_SERVICE_URL` и `ORDER_SERVICE_URL` должны указывать на работающие сервисы.
