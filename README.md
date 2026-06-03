# Светолюкс — микросервисы

| Сервис | Порт | Swagger |
| --- | --- | --- |
| Product Service | 3001 | http://localhost:3001/docs |
| Order Service | 3002 | http://localhost:3002/docs |
| Admin Service | 3003 | http://localhost:3003/docs |

Панель управления (Admin Service) — шлюз с авторизацией менеджера по логину и
паролю (по умолчанию `admin` / `admin123`); проксирует управление товарами и
заказами в Product и Order сервисы.

## Запуск

```bash
docker compose up --build
```

При первом старте Product Service наполняет БД 3 категориями и 20 товарами.

## Локальный запуск без Docker

В каждом сервисе есть `pyproject.toml`. Поднимите PostgreSQL, заполните `.env` (см. `.env.example`) и запустите:

```bash
cd product-service
pip install .
uvicorn app.main:app --port 3001 --reload
```

Аналогично для `order-service` (плюс переменная `PRODUCT_SERVICE_URL`).
