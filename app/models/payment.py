"""
Payment Entity

Represents payment information associated with a customer order.
"""

from __future__ import annotations

from datetime import datetime
from decimal import Decimal
from typing import TYPE_CHECKING

from sqlalchemy import DateTime
from sqlalchemy import Enum
from sqlalchemy import ForeignKey
from sqlalchemy import Index
from sqlalchemy import Numeric
from sqlalchemy import String
from sqlalchemy import func
from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column
from sqlalchemy.orm import relationship

from app.models.base_model import BaseModel

from app.models.enums import (
    PaymentMethod,
    PaymentStatus,
)

if TYPE_CHECKING:
    from app.models.order import Order



class Payment(BaseModel):
    """
    Payment Transaction
    """

    __tablename__ = "payments"

    # ----------------------------------------------------
    # Primary Key
    # ----------------------------------------------------

    id: Mapped[int] = mapped_column(
        primary_key=True,
        autoincrement=True,
    )

    # ----------------------------------------------------
    # Foreign Key
    # ----------------------------------------------------

    order_id: Mapped[int] = mapped_column(
        ForeignKey(
            "orders.id",
            name="fk_payment_order",
        ),
        nullable=False,
        unique=True,
    )

    # ----------------------------------------------------
    # Business Columns
    # ----------------------------------------------------

    payment_reference: Mapped[str] = mapped_column(
        String(40),
        unique=True,
        nullable=False,
    )

    payment_method: Mapped[PaymentMethod] = mapped_column(
    Enum(
        PaymentMethod,
        name="payment_method_enum",
    ),
    nullable=False,
    )

    payment_status: Mapped[PaymentStatus] = mapped_column(
    Enum(
        PaymentStatus,
        name="payment_status_enum",
    ),
    nullable=False,
    )

    amount: Mapped[Decimal] = mapped_column(
        Numeric(12, 2),
        nullable=False,
    )

    payment_date: Mapped[datetime] = mapped_column(
        DateTime,
        server_default=func.now(),
        nullable=False,
    )

    # ----------------------------------------------------
    # Relationships
    # ----------------------------------------------------

    order: Mapped["Order"] = relationship(
        back_populates="payment",
    )

    # ----------------------------------------------------
    # Indexes
    # ----------------------------------------------------

    __table_args__ = (
        Index(
            "idx_payment_reference",
            "payment_reference",
        ),
        Index(
            "idx_payment_status",
            "payment_status",
        ),
        Index(
            "idx_payment_method",
            "payment_method",
        ),
    )

    # ----------------------------------------------------
    # Representation
    # ----------------------------------------------------

    def __repr__(self):

        return (
            f"Payment("
            f"id={self.id}, "
            f"reference='{self.payment_reference}', "
            f"amount={self.amount})"
        )