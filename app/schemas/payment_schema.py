"""
=========================================================
Enterprise AI Framework

Payment Schema

Author : Siba Prasad Dash
Project : Atlas Enterprise SQL Intelligence Agent
=========================================================
"""

from __future__ import annotations

from datetime import datetime
from decimal import Decimal

from pydantic import ConfigDict
from pydantic import Field

from app.models.enums import (
    PaymentMethod,
    PaymentStatus,
)

from .base_schema import BaseSchema


# =====================================================
# Base
# =====================================================

class PaymentBase(BaseSchema):
    """
    Base Payment DTO
    """

    order_id: int

    payment_reference: str

    payment_method: PaymentMethod

    payment_status: PaymentStatus

    amount: Decimal = Field(gt=0)

    payment_date: datetime | None = None


# =====================================================
# Create
# =====================================================

class PaymentCreate(PaymentBase):
    """
    Create Payment DTO
    """

    pass


# =====================================================
# Update
# =====================================================

class PaymentUpdate(BaseSchema):
    """
    Update Payment DTO
    """

    payment_method: PaymentMethod | None = None

    payment_status: PaymentStatus | None = None

    amount: Decimal | None = None


# =====================================================
# Response
# =====================================================

class PaymentResponse(PaymentBase):
    """
    Payment Response DTO
    """

    id: int

    model_config = ConfigDict(
        from_attributes=True
    )