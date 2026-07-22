"""
=========================================================
Enterprise AI Framework

Payment Schema

Author : Siba Prasad Dash
Version : 1.0
=========================================================
"""

from __future__ import annotations

from datetime import datetime
from decimal import Decimal

from app.models.enums import (
    PaymentMethod,
    PaymentStatus,
)

from .base_schema import BaseSchema


class PaymentBase(BaseSchema):
    """
    Base Payment DTO
    """

    order_id: int

    payment_reference: str

    payment_method: PaymentMethod

    payment_status: PaymentStatus

    amount: Decimal

    payment_date: datetime | None = None


class PaymentCreate(PaymentBase):
    """
    Create Payment DTO
    """

    pass


class PaymentUpdate(BaseSchema):
    """
    Update Payment DTO
    """

    payment_method: PaymentMethod | None = None

    payment_status: PaymentStatus | None = None

    amount: Decimal | None = None


class PaymentResponse(PaymentBase):
    """
    Payment Response DTO
    """

    id: int