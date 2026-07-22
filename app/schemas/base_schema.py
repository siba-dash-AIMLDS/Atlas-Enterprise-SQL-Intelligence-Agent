"""
=========================================================
Enterprise AI Framework

Base Schema

Author : Siba Prasad Dash
Version : 1.0
=========================================================
"""

from __future__ import annotations

from datetime import datetime

from pydantic import BaseModel
from pydantic import ConfigDict


class BaseSchema(BaseModel):
    """
    Base DTO

    All DTOs inherit from this class.
    """

    model_config = ConfigDict(
        from_attributes=True,
        populate_by_name=True,
        validate_assignment=True,
        extra="ignore",
    )


class TimestampSchema(BaseSchema):
    """
    Common timestamp fields.
    """

    created_at: datetime | None = None
    updated_at: datetime | None = None