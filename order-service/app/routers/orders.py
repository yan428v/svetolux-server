from decimal import Decimal

import httpx
from fastapi import APIRouter, Depends, HTTPException, Query, Request, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.database import get_session
from app.enums import OrderStatus
from app.models import Order, OrderItem
from app.product_client import ProductServiceClient, ProductSnapshot
from app.schemas import OrderCreate, OrderRead, OrderStatusUpdate

router = APIRouter(prefix="/orders", tags=["orders"])


def _get_product_client(request: Request) -> ProductServiceClient:
    return request.app.state.product_client


def _get_http_client(request: Request) -> httpx.AsyncClient:
    return request.app.state.http_client


async def _load_order_or_404(session: AsyncSession, order_id: int) -> Order:
    stmt = (
        select(Order)
        .where(Order.id == order_id)
        .options(selectinload(Order.items))
    )
    result = await session.execute(stmt)
    order: Order | None = result.scalar_one_or_none()
    if order is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={"error": f"Order {order_id} not found", "code": "ORDER_NOT_FOUND"},
        )
    return order


@router.post("", response_model=OrderRead, status_code=status.HTTP_201_CREATED)
async def create_order(
    payload: OrderCreate,
    session: AsyncSession = Depends(get_session),
    product_client: ProductServiceClient = Depends(_get_product_client),
    http_client: httpx.AsyncClient = Depends(_get_http_client),
) -> Order:
    aggregated: dict[int, int] = {}
    for item in payload.items:
        aggregated[item.product_id] = aggregated.get(item.product_id, 0) + item.quantity

    snapshots: dict[int, ProductSnapshot] = {}
    for product_id, qty in aggregated.items():
        snapshot: ProductSnapshot = await product_client.get_product(http_client, product_id)
        if not snapshot.is_active:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail={
                    "error": f"Product {product_id} is not active",
                    "code": "PRODUCT_INACTIVE",
                },
            )
        if snapshot.stock < qty:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail={
                    "error": (
                        f"Insufficient stock for product {product_id}: "
                        f"requested {qty}, available {snapshot.stock}"
                    ),
                    "code": "INSUFFICIENT_STOCK",
                },
            )
        snapshots[product_id] = snapshot

    total: Decimal = Decimal("0.00")
    items: list[OrderItem] = []
    for item in payload.items:
        snapshot = snapshots[item.product_id]
        items.append(
            OrderItem(
                product_id=snapshot.id,
                product_name=snapshot.name,
                price=snapshot.price,
                quantity=item.quantity,
            )
        )
        total += snapshot.price * item.quantity

    order: Order = Order(
        customer_name=payload.customer_name,
        customer_email=payload.customer_email,
        customer_phone=payload.customer_phone,
        delivery_address=payload.delivery_address,
        delivery_type=payload.delivery_type,
        status=OrderStatus.NEW,
        total_price=total,
        items=items,
    )
    session.add(order)
    await session.flush()

    for product_id, qty in aggregated.items():
        snapshot = snapshots[product_id]
        await product_client.update_stock(
            http_client, product_id, snapshot.stock - qty
        )

    await session.commit()
    await session.refresh(order, attribute_names=["items"])
    return order


@router.get("", response_model=list[OrderRead])
async def list_orders(
    status_filter: OrderStatus | None = Query(default=None, alias="status"),
    session: AsyncSession = Depends(get_session),
) -> list[Order]:
    stmt = select(Order).options(selectinload(Order.items)).order_by(Order.id.desc())
    if status_filter is not None:
        stmt = stmt.where(Order.status == status_filter)
    result = await session.execute(stmt)
    return list(result.scalars().all())


@router.get("/{order_id}", response_model=OrderRead)
async def get_order(
    order_id: int,
    session: AsyncSession = Depends(get_session),
) -> Order:
    return await _load_order_or_404(session, order_id)


@router.patch("/{order_id}/status", response_model=OrderRead)
async def update_order_status(
    order_id: int,
    payload: OrderStatusUpdate,
    session: AsyncSession = Depends(get_session),
) -> Order:
    order: Order = await _load_order_or_404(session, order_id)
    order.status = payload.status
    await session.commit()
    await session.refresh(order)
    return order
