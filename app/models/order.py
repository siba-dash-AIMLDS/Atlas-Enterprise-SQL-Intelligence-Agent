"""
Order Entity

Represents a customer sales order.
"""

from __future__ import annotations

from datetime import datetime
from decimal import Decimal
from typing import TYPE_CHECKING

from sqlalchemy import DateTime
from sqlalchemy import ForeignKey
from sqlalchemy import Index
from sqlalchemy import Numeric
#from sqlalchemy import String
from sqlalchemy import Enum
from sqlalchemy import String
from app.models.enums import OrderStatus
#from app.models.enums import OrderPriority
from sqlalchemy import func
from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column
from sqlalchemy.orm import relationship

from app.models.base_model import BaseModel

if TYPE_CHECKING:
    from app.models.customer import Customer
    from app.models.employee import Employee
    from app.models.order_item import OrderItem
    from app.models.payment import Payment


class Order(BaseModel):
    """
    Customer Order
    """

    __tablename__ = "orders"

    # --------------------------------------------------
    # Primary Key
    # --------------------------------------------------

    id: Mapped[int] = mapped_column(
        primary_key=True,
        autoincrement=True,
    )

    # --------------------------------------------------
    # Business Columns
    # --------------------------------------------------

    order_number: Mapped[str] = mapped_column(
        String(30),
        unique=True,
        nullable=False,
    )

    order_date: Mapped[datetime] = mapped_column(
        DateTime,
        server_default=func.now(),
        nullable=False,
    )

    order_status: Mapped[OrderStatus] = mapped_column(
    Enum(
        OrderStatus,
        name="order_status_enum",
    ),
    nullable=False,
    default=OrderStatus.COMPLETED,
    )

 
    total_amount: Mapped[Decimal] = mapped_column(
        Numeric(12, 2),
        nullable=False,
    )

    # --------------------------------------------------
    # Foreign Keys
    # --------------------------------------------------

    customer_id: Mapped[int] = mapped_column(
        ForeignKey(
            "customers.id",
            name="fk_order_customer",
        ),
        nullable=False,
    )

    employee_id: Mapped[int] = mapped_column(
        ForeignKey(
            "employees.id",
            name="fk_order_employee",
        ),
        nullable=False,
    )

    # --------------------------------------------------
    # Relationships
    # --------------------------------------------------

    customer: Mapped["Customer"] = relationship(
        back_populates="orders",
    )

    employee: Mapped["Employee"] = relationship(
        back_populates="orders",
    )

    order_items: Mapped[list["OrderItem"]] = relationship(
        back_populates="order",
        cascade="all, delete-orphan",
    )

    payment: Mapped["Payment"] = relationship(
        back_populates="order",
        uselist=False,
        cascade="all, delete-orphan",
    )

    # --------------------------------------------------
    # Indexes
    # --------------------------------------------------

    __table_args__ = (
        Index("idx_order_number", "order_number"),
        Index("idx_order_customer", "customer_id"),
        Index("idx_order_employee", "employee_id"),
        Index("idx_order_date", "order_date"),
    )

    # --------------------------------------------------
    # Representation
    # --------------------------------------------------

    def __repr__(self) -> str:
        return (
            f"Order("
            f"id={self.id}, "
            f"order_number='{self.order_number}', "
            f"total_amount={self.total_amount})"
        )