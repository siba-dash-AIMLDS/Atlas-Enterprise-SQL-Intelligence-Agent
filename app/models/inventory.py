"""
Inventory Entity

Represents the current inventory information for a product.
"""

from __future__ import annotations

from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import DateTime
from sqlalchemy import ForeignKey
from sqlalchemy import Index
from sqlalchemy import Integer
from sqlalchemy import func
from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column
from sqlalchemy.orm import relationship

from app.models.base_model import BaseModel

if TYPE_CHECKING:
    from app.models.product import Product


class Inventory(BaseModel):
    """
    Inventory Master
    """

    __tablename__ = "inventory"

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

    product_id: Mapped[int] = mapped_column(
        ForeignKey(
            "products.id",
            name="fk_inventory_product",
        ),
        nullable=False,
        unique=True,
    )

    # --------------------------------------------------
    # Business Columns
    # --------------------------------------------------

    quantity_in_stock: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        default=0,
    )

    reorder_level: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        default=10,
    )

    maximum_stock: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        default=500,
    )

    last_restocked: Mapped[datetime] = mapped_column(
        DateTime,
        server_default=func.now(),
        nullable=False,
    )

    # --------------------------------------------------
    # Relationships
    # --------------------------------------------------

    product: Mapped["Product"] = relationship(
        back_populates="inventory",
    )

    # --------------------------------------------------
    # Indexes
    # --------------------------------------------------

    __table_args__ = (
        Index("idx_inventory_product", "product_id"),
        Index("idx_inventory_quantity", "quantity_in_stock"),
        Index("idx_inventory_reorder", "reorder_level"),
    )

    # --------------------------------------------------
    # Representation
    # --------------------------------------------------

    def __repr__(self) -> str:
        return (
            f"Inventory("
            f"id={self.id}, "
            f"product_id={self.product_id}, "
            f"quantity={self.quantity_in_stock})"
        )