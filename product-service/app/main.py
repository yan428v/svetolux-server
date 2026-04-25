from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import settings
from app.database import Base, SessionFactory, engine
from app.errors import register_error_handlers
from app.routers import categories, products
from app.seed import seed_initial_data


@asynccontextmanager
async def lifespan(_: FastAPI) -> AsyncIterator[None]:
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    if settings.seed_on_startup:
        async with SessionFactory() as session:
            await seed_initial_data(session)
    yield
    await engine.dispose()


app: FastAPI = FastAPI(
    title="Светолюкс — Product Service",
    description="Микросервис управления товарами интернет-магазина «Светолюкс»",
    version="1.0.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

register_error_handlers(app)

app.include_router(products.router, prefix="/api")
app.include_router(categories.router, prefix="/api")


@app.get("/health", tags=["health"])
async def health() -> dict[str, str]:
    return {"status": "ok"}
