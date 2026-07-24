"""
=========================================================
Enterprise AI Framework

Inventory Schema

Author : Siba Prasad Dash
Version : 1.0
=========================================================
"""

from __future__ import annotations

from datetime import datetime

from pydantic import Field

from .base_schema import BaseSchema
from pydantic import ConfigDict


class InventoryBase(BaseSchema):
    """
    Base Inventory DTO
    """

    product_id: int

    quantity_in_stock: int = Field(ge=0)

    reorder_level: int = Field(ge=0)

    maximum_stock: int = Field(ge=0)

    last_restocked: datetime | None = None


class InventoryCreate(InventoryBase):
    """
    Create Inventory DTO
    """

    pass


class InventoryUpdate(BaseSchema):
    """
    Update Inventory DTO
    """

    quantity_in_stock: int | None = Field(
        default=None,
        ge=0,
    )

    reorder_level: int | None = Field(
        default=None,
        ge=0,
    )

    maximum_stock: int | None = Field(
        default=None,
        ge=0,
    )


class InventoryResponse(InventoryBase):

    id: int

    model_config = ConfigDict(
        from_attributes=True
    )