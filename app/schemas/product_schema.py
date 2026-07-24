"""
=========================================================
Enterprise AI Framework

Product Schema

Author : Siba Prasad Dash
Version : 1.0
=========================================================
"""

from __future__ import annotations

from decimal import Decimal

from pydantic import Field

from .base_schema import BaseSchema
from pydantic import ConfigDict

class ProductBase(BaseSchema):
    """
    Base Product DTO
    """

    product_code: str = Field(max_length=20)

    product_name: str = Field(max_length=150)

    description: str | None = Field(
        default=None,
        max_length=500,
    )

    unit_price: Decimal

    cost_price: Decimal

    category_id: int

    supplier_id: int


class ProductCreate(ProductBase):
    """
    Create Product DTO
    """

    pass


class ProductUpdate(BaseSchema):
    """
    Update Product DTO
    """

    product_name: str | None = None

    description: str | None = None

    unit_price: Decimal | None = None

    cost_price: Decimal | None = None

    category_id: int | None = None

    supplier_id: int | None = None


class ProductResponse(ProductBase):
    """
    Product Response DTO
    """

    id: int
    model_config = ConfigDict(
        from_attributes=True
    )