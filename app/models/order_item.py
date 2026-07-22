"""
Order Item Entity

Represents an individual product within an order.
"""

from __future__ import annotations

from decimal import Decimal
from typing import TYPE_CHECKING

from sqlalchemy import ForeignKey
from sqlalchemy import Index
from sqlalchemy import Integer
from sqlalchemy import Numeric
from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column
from sqlalchemy.orm import relationship

from app.models.base_model import BaseModel

if TYPE_CHECKING:
    from app.models.order import Order
    from app.models.product import Product


class OrderItem(BaseModel):
    """
    Order Line Item
    """

    __tablename__ = "order_items"

    # --------------------------------------------------
    # Primary Key
    # --------------------------------------------------

    id: Mapped[int] = mapped_column(
        primary_key=True,
        autoincrement=True,
    )

    # --------------------------------------------------
    # Foreign Keys
    # --------------------------------------------------

    order_id: Mapped[int] = mapped_column(
        ForeignKey(
            "orders.id",
            name="fk_orderitem_order",
        ),
        nullable=False,
    )

    product_id: Mapped[int] = mapped_column(
        ForeignKey(
            "products.id",
            name="fk_orderitem_product",
        ),
        nullable=False,
    )

    # --------------------------------------------------
    # Business Columns
    # --------------------------------------------------

    quantity: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
    )

    unit_price: Mapped[Decimal] = mapped_column(
        Numeric(10, 2),
        nullable=False,
    )

    line_total: Mapped[Decimal] = mapped_column(
        Numeric(12, 2),
        nullable=False,
    )

    # --------------------------------------------------
    # Relationships
    # --------------------------------------------------

    order: Mapped["Order"] = relationship(
        back_populates="order_items",
    )

    product: Mapped["Product"] = relationship(
        back_populates="order_items",
    )

    # --------------------------------------------------
    # Indexes
    # --------------------------------------------------

    __table_args__ = (
        Index("idx_orderitem_order", "order_id"),
        Index("idx_orderitem_product", "product_id"),
    )

    # --------------------------------------------------
    # Representation
    # --------------------------------------------------

    def __repr__(self) -> str:
        return (
            f"OrderItem("
            f"id={self.id}, "
            f"order_id={self.order_id}, "
            f"product_id={self.product_id}, "
            f"quantity={self.quantity})"
        )   