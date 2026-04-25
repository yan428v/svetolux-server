from decimal import Decimal

import httpx
from fastapi import HTTPException, status
from pydantic import BaseModel, ConfigDict


class ProductSnapshot(BaseModel):
    model_config = ConfigDict(extra="ignore")

    id: int
    name: str
    price: Decimal
    stock: int
    is_active: bool


class ProductServiceClient:
    def __init__(self, base_url: str) -> None:
        self._base_url: str = base_url.rstrip("/")

    async def get_product(
        self, client: httpx.AsyncClient, product_id: int
    ) -> ProductSnapshot:
        url: str = f"{self._base_url}/api/products/{product_id}"
        try:
            response: httpx.Response = await client.get(url)
        except httpx.HTTPError as exc:
            raise HTTPException(
                status_code=status.HTTP_502_BAD_GATEWAY,
                detail={
                    "error": f"Product service unreachable: {exc}",
                    "code": "PRODUCT_SERVICE_UNAVAILABLE",
                },
            ) from exc

        if response.status_code == 404:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail={
                    "error": f"Product {product_id} not found",
                    "code": "PRODUCT_NOT_FOUND",
                },
            )
        if response.status_code != 200:
            raise HTTPException(
                status_code=status.HTTP_502_BAD_GATEWAY,
                detail={
                    "error": (
                        f"Product service returned {response.status_code}: "
                        f"{response.text}"
                    ),
                    "code": "PRODUCT_SERVICE_ERROR",
                },
            )
        return ProductSnapshot.model_validate(response.json())

    async def update_stock(
        self, client: httpx.AsyncClient, product_id: int, new_stock: int
    ) -> None:
        url: str = f"{self._base_url}/api/products/{product_id}"
        try:
            response: httpx.Response = await client.put(url, json={"stock": new_stock})
        except httpx.HTTPError as exc:
            raise HTTPException(
                status_code=status.HTTP_502_BAD_GATEWAY,
                detail={
                    "error": f"Product service unreachable: {exc}",
                    "code": "PRODUCT_SERVICE_UNAVAILABLE",
                },
            ) from exc
        if response.status_code != 200:
            raise HTTPException(
                status_code=status.HTTP_502_BAD_GATEWAY,
                detail={
                    "error": (
                        f"Failed to update stock for product {product_id}: "
                        f"{response.status_code} {response.text}"
                    ),
                    "code": "PRODUCT_STOCK_UPDATE_FAILED",
                },
            )
