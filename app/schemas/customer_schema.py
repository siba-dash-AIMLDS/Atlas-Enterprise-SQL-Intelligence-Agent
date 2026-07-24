"""
=========================================================
Enterprise AI Framework

Customer Schema

Author : Siba Prasad Dash
Version : 1.0
=========================================================
"""

from __future__ import annotations

from pydantic import EmailStr
from pydantic import Field

from .base_schema import BaseSchema


class CustomerBase(BaseSchema):
    """
    Base Customer DTO
    """

    customer_code: str = Field(max_length=20)

    first_name: str = Field(max_length=100)

    last_name: str = Field(max_length=100)

    email: EmailStr

    phone: str | None = Field(
        default=None,
        max_length=30,
    )

    address: str | None = Field(
        default=None,
        max_length=255,
    )

    city: str | None = Field(
        default=None,
        max_length=100,
    )

    state: str | None = Field(
        default=None,
        max_length=100,
    )

    country: str | None = Field(
        default=None,
        max_length=100,
    )

    postal_code: str | None = Field(
        default=None,
        max_length=20,
    )

    region_id: int


class CustomerCreate(CustomerBase):
    """
    Create Customer DTO
    """

    pass


class CustomerUpdate(BaseSchema):
    """
    Update Customer DTO
    """

    first_name: str | None = None

    last_name: str | None = None

    email: EmailStr | None = None

    phone: str | None = None

    address: str | None = None

    city: str | None = None

    state: str | None = None

    country: str | None = None

    postal_code: str | None = None

    region_id: int | None = None


class CustomerResponse(CustomerBase):
    """
    Customer Response DTO
    """

    id: int