import httpx
from fastapi import APIRouter, Depends, Request
from fastapi.responses import JSONResponse

from app.config import settings
from app.security import require_auth
from app.upstream import proxy

router = APIRouter(prefix="/orders", tags=["admin-orders"])

_ORDERS_URL: str = f"{settings.order_service_url.rstrip('/')}/api/orders"


def _get_http_client(request: Request) -> httpx.AsyncClient:
    return request.app.state.http_client


@router.get("")
async def list_orders(
    request: Request,
    client: httpx.AsyncClient = Depends(_get_http_client),
    _: str = Depends(require_auth),
) -> JSONResponse:
    return await proxy(
        client, "GET", _ORDERS_URL, content=None, params=dict(request.query_params)
    )


@router.get("/{order_id}")
async def get_order(
    order_id: int,
    client: httpx.AsyncClient = Depends(_get_http_client),
    _: str = Depends(require_auth),
) -> JSONResponse:
    return await proxy(
        client, "GET", f"{_ORDERS_URL}/{order_id}", content=None, params=None
    )


@router.patch("/{order_id}/status")
async def update_order_status(
    order_id: int,
    request: Request,
    client: httpx.AsyncClient = Depends(_get_http_client),
    _: str = Depends(require_auth),
) -> JSONResponse:
    return await proxy(
        client,
        "PATCH",
        f"{_ORDERS_URL}/{order_id}/status",
        content=await request.body(),
        params=None,
    )
