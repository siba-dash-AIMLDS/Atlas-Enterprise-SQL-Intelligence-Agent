"""
Employee Entity
Represents employees responsible for managing customer orders.
"""

from __future__ import annotations

from datetime import date
from typing import TYPE_CHECKING

from sqlalchemy import Date
from sqlalchemy import ForeignKey
from sqlalchemy import Index
from sqlalchemy import String
from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column
from sqlalchemy.orm import relationship

from app.models.base_model import BaseModel

if TYPE_CHECKING:
    from app.models.region import Region
    from app.models.order import Order


class Employee(BaseModel):
    """
    Employee Master
    """

    __tablename__ = "employees"

    id: Mapped[int] = mapped_column(
        primary_key=True,
        autoincrement=True,
    )

    employee_code: Mapped[str] = mapped_column(
        String(20),
        unique=True,
        nullable=False,
    )

    first_name: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )

    last_name: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )

    email: Mapped[str] = mapped_column(
        String(150),
        unique=True,
        nullable=False,
    )

    phone: Mapped[str | None] = mapped_column(
        String(20),
        nullable=True,
    )

    designation: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )

    hire_date: Mapped[date] = mapped_column(
        Date,
        nullable=False,
    )

    region_id: Mapped[int] = mapped_column(
        ForeignKey("regions.id"),
        nullable=False,
    )

    # -------------------------
    # Relationships
    # -------------------------

    region: Mapped["Region"] = relationship(
        back_populates="employees",
    )

    orders: Mapped[list["Order"]] = relationship(
        back_populates="employee",
        cascade="all, delete-orphan",
    )

    # -------------------------
    # Indexes
    # -------------------------

    __table_args__ = (
        Index("idx_employee_code", "employee_code"),
        Index("idx_employee_email", "email"),
        Index("idx_employee_region", "region_id"),
        Index("idx_employee_designation", "designation"),
    )

    def __repr__(self) -> str:
        return (
            f"Employee("
            f"id={self.id}, "
            f"employee_code='{self.employee_code}', "
            f"name='{self.first_name} {self.last_name}')"
        )