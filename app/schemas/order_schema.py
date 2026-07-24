"""
=========================================================
Enterprise AI Framework

Order Schema

Author : Siba Prasad Dash
Project : Atlas Enterprise SQL Intelligence Agent
=========================================================
"""

from __future__ import annotations

from datetime import datetime
from decimal import Decimal

from pydantic import ConfigDict
from pydantic import Field

from app.models.enums import OrderStatus

from .base_schema import BaseSchema


# =====================================================
# Order Item
# =====================================================

class OrderItemCreate(BaseSchema):
    """
    Order Line Item DTO
    """

    product_id: int

    quantity: int = Field(
        gt=0
    )


# =====================================================
# Base Order
# =====================================================

class OrderBase(BaseSchema):
    """
    Base Order DTO
    """

    order_number: str

    order_date: datetime | None = None

    customer_id: int

    employee_id: int

    order_status: OrderStatus

    total_amount: Decimal


# =====================================================
# Create
# =====================================================

class OrderCreate(OrderBase):
    """
    Create Order DTO
    """

    items: list[OrderItemCreate]


# =====================================================
# Update
# =====================================================

class OrderUpdate(BaseSchema):
    """
    Update Order DTO
    """

    order_status: OrderStatus | None = None

    total_amount: Decimal | None = None


# =====================================================
# Update Status
# =====================================================

class OrderStatusUpdate(BaseSchema):
    """
    Update Order Status DTO
    """

    order_status: OrderStatus


# =====================================================
# Response
# =====================================================

class OrderResponse(OrderBase):
    """
    Order Response DTO
    """

    id: int

    model_config = ConfigDict(
        from_attributes=True
    )