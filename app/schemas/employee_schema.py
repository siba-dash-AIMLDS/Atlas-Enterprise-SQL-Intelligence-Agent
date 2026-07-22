"""
=========================================================
Enterprise AI Framework

Employee Schema

Author : Siba Prasad Dash
Version : 1.0
=========================================================
"""

from __future__ import annotations

from datetime import date

from pydantic import EmailStr
from pydantic import Field

from .base_schema import BaseSchema


class EmployeeBase(BaseSchema):
    """
    Base Employee DTO
    """

    employee_code: str = Field(
        max_length=20,
    )

    first_name: str = Field(
        max_length=100,
    )

    last_name: str = Field(
        max_length=100,
    )

    email: EmailStr

    phone: str | None = Field(
        default=None,
        max_length=20,
    )

    designation: str = Field(
        max_length=100,
    )

    hire_date: date

    region_id: int


class EmployeeCreate(EmployeeBase):
    """
    Create Employee DTO
    """

    pass


class EmployeeUpdate(BaseSchema):
    """
    Update Employee DTO
    """

    first_name: str | None = None

    last_name: str | None = None

    email: EmailStr | None = None

    phone: str | None = None

    designation: str | None = None

    hire_date: date | None = None

    region_id: int | None = None


class EmployeeResponse(EmployeeBase):
    """
    Employee Response DTO
    """

    id: int