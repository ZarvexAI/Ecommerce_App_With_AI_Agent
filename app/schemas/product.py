from pydantic import BaseModel, Field
from app.dependencies import require_admin
from typing import Optional

class ProductValidations(BaseModel):
    name: str = Field(min_length=1, max_length=150)
    description: str = Field(min_length=1, max_length=500)
    price: float = Field(gt=0)
    stock_quantity: int = Field(ge=0)
    low_stock_limit: int = Field(default=5, ge=0)
    category: str = Field(min_length=1, max_length=100)
    image_url: str | None = None


class StockValidations(BaseModel):
    quantity: int 


class ProductUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=1, max_length=150)
    description: str | None = Field(default=None, min_length=1, max_length=500)
    price: float | None = Field(default=None, gt=0)
    stock_quantity: int | None = Field(default=None, ge=0)
    low_stock_limit: int | None = Field(default=None, ge=0)
    category: str | None = Field(default=None, min_length=1, max_length=100)
    image_url: str | None = None