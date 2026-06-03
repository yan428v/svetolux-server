import httpx
from fastapi import APIRouter, Depends, Request
from fastapi.responses import JSONResponse

from app.config import settings
from app.security import require_auth
from app.upstream import proxy

router = APIRouter(tags=["admin-products"])

_PRODUCTS_URL: str = f"{settings.product_service_url.rstrip('/')}/api/products"
_CATEGORIES_URL: str = f"{settings.product_service_url.rstrip('/')}/api/categories"


def _get_http_client(request: Request) -> httpx.AsyncClient:
    return request.app.state.http_client


@router.get("/categories")
async def list_categories(
    client: httpx.AsyncClient = Depends(_get_http_client),
    _: str = Depends(require_auth),
) -> JSONResponse:
    return await proxy(client, "GET", _CATEGORIES_URL, content=None, params=None)


@router.get("/products")
async def list_products(
    request: Request,
    client: httpx.AsyncClient = Depends(_get_http_client),
    _: str = Depends(require_auth),
) -> JSONResponse:
    return await proxy(
        client, "GET", _PRODUCTS_URL, content=None, params=dict(request.query_params)
    )


@router.get("/products/{product_id}")
async def get_product(
    product_id: int,
    client: httpx.AsyncClient = Depends(_get_http_client),
    _: str = Depends(require_auth),
) -> JSONResponse:
    return await proxy(
        client, "GET", f"{_PRODUCTS_URL}/{product_id}", content=None, params=None
    )


@router.post("/products")
async def create_product(
    request: Request,
    client: httpx.AsyncClient = Depends(_get_http_client),
    _: str = Depends(require_auth),
) -> JSONResponse:
    return await proxy(
        client, "POST", _PRODUCTS_URL, content=await request.body(), params=None
    )


@router.put("/products/{product_id}")
async def update_product(
    product_id: int,
    request: Request,
    client: httpx.AsyncClient = Depends(_get_http_client),
    _: str = Depends(require_auth),
) -> JSONResponse:
    return await proxy(
        client,
        "PUT",
        f"{_PRODUCTS_URL}/{product_id}",
        content=await request.body(),
        params=None,
    )


@router.delete("/products/{product_id}")
async def delete_product(
    product_id: int,
    client: httpx.AsyncClient = Depends(_get_http_client),
    _: str = Depends(require_auth),
) -> JSONResponse:
    return await proxy(
        client, "DELETE", f"{_PRODUCTS_URL}/{product_id}", content=None, params=None
    )
