from fastapi import APIRouter, Depends, HTTPException, Query, Response, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_session
from app.models import Category, Product
from app.schemas import ProductCreate, ProductRead, ProductUpdate

router = APIRouter(prefix="/products", tags=["products"])


async def _load_product_or_404(session: AsyncSession, product_id: int) -> Product:
    product: Product | None = await session.get(Product, product_id)
    if product is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={"error": f"Product {product_id} not found", "code": "PRODUCT_NOT_FOUND"},
        )
    return product


async def _validate_category(session: AsyncSession, category_id: int | None) -> None:
    if category_id is None:
        return
    category: Category | None = await session.get(Category, category_id)
    if category is None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail={
                "error": f"Category {category_id} does not exist",
                "code": "CATEGORY_NOT_FOUND",
            },
        )


@router.get("", response_model=list[ProductRead])
async def list_products(
    category: int | None = Query(default=None, description="Фильтр по category_id"),
    is_active: bool | None = Query(default=None),
    session: AsyncSession = Depends(get_session),
) -> list[Product]:
    stmt = select(Product).order_by(Product.id)
    if category is not None:
        stmt = stmt.where(Product.category_id == category)
    if is_active is not None:
        stmt = stmt.where(Product.is_active == is_active)
    result = await session.execute(stmt)
    return list(result.scalars().all())


@router.get("/{product_id}", response_model=ProductRead)
async def get_product(
    product_id: int,
    session: AsyncSession = Depends(get_session),
) -> Product:
    return await _load_product_or_404(session, product_id)


@router.post("", response_model=ProductRead, status_code=status.HTTP_201_CREATED)
async def create_product(
    payload: ProductCreate,
    session: AsyncSession = Depends(get_session),
) -> Product:
    await _validate_category(session, payload.category_id)
    product: Product = Product(**payload.model_dump())
    session.add(product)
    await session.commit()
    await session.refresh(product)
    return product


@router.put("/{product_id}", response_model=ProductRead)
async def update_product(
    product_id: int,
    payload: ProductUpdate,
    session: AsyncSession = Depends(get_session),
) -> Product:
    product: Product = await _load_product_or_404(session, product_id)
    updates: dict[str, object] = payload.model_dump(exclude_unset=True)
    if "category_id" in updates:
        await _validate_category(session, updates["category_id"])  # type: ignore[arg-type]
    for field, value in updates.items():
        setattr(product, field, value)
    await session.commit()
    await session.refresh(product)
    return product


@router.delete("/{product_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_product(
    product_id: int,
    session: AsyncSession = Depends(get_session),
) -> Response:
    product: Product = await _load_product_or_404(session, product_id)
    await session.delete(product)
    await session.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)
