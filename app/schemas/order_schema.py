"""
=========================================================
Enterprise AI Framework

Order Schema

Author : Siba Prasad Dash
Version : 1.0
=========================================================
"""

from __future__ import annotations

from datetime import datetime
from decimal import Decimal

from app.models.enums import OrderStatus

from .base_schema import BaseSchema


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


class OrderCreate(OrderBase):
    """
    Create Order DTO
    """

    pass


class OrderUpdate(BaseSchema):
    """
    Update Order DTO
    """

    order_status: OrderStatus | None = None

    total_amount: Decimal | None = None


class OrderResponse(OrderBase):
    """
    Order Response DTO
    """

    id: int