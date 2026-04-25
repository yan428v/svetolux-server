from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field


class CategoryRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    created_at: datetime


class ProductBase(BaseModel):
    name: str = Field(min_length=1, max_length=200)
    description: str | None = None
    price: Decimal = Field(gt=0, max_digits=10, decimal_places=2)
    image_url: str | None = Field(default=None, max_length=500)
    category_id: int | None = None
    power_watts: int | None = Field(default=None, ge=0)
    base_type: str | None = Field(default=None, max_length=20)
    color_temp: int | None = Field(default=None, ge=0)
    stock: int = Field(ge=0)
    is_active: bool = True


class ProductCreate(ProductBase):
    pass


class ProductUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=1, max_length=200)
    description: str | None = None
    price: Decimal | None = Field(default=None, gt=0, max_digits=10, decimal_places=2)
    image_url: str | None = Field(default=None, max_length=500)
    category_id: int | None = None
    power_watts: int | None = Field(default=None, ge=0)
    base_type: str | None = Field(default=None, max_length=20)
    color_temp: int | None = Field(default=None, ge=0)
    stock: int | None = Field(default=None, ge=0)
    is_active: bool | None = None


class ProductRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    description: str | None
    price: Decimal
    image_url: str | None
    category_id: int | None
    power_watts: int | None
    base_type: str | None
    color_temp: int | None
    stock: int
    is_active: bool
    created_at: datetime
    updated_at: datetime
