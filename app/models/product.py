"""
Product Entity

Represents products available for sale within the Enterprise SQL
Intelligence Platform.
"""

from __future__ import annotations

from decimal import Decimal
from typing import TYPE_CHECKING

from sqlalchemy import ForeignKey
from sqlalchemy import Index
from sqlalchemy import Numeric
from sqlalchemy import String
from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column
from sqlalchemy.orm import relationship

from app.models.base_model import BaseModel

if TYPE_CHECKING:
    from app.models.category import Category
    from app.models.supplier import Supplier
    from app.models.inventory import Inventory
    from app.models.order_item import OrderItem


class Product(BaseModel):
    """
    Product Master
    """

    __tablename__ = "products"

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

    product_code: Mapped[str] = mapped_column(
        String(20),
        unique=True,
        nullable=False,
    )

    product_name: Mapped[str] = mapped_column(
        String(150),
        nullable=False,
    )

    description: Mapped[str | None] = mapped_column(
        String(500),
        nullable=True,
    )

    unit_price: Mapped[Decimal] = mapped_column(
        Numeric(10, 2),
        nullable=False,
    )

    cost_price: Mapped[Decimal] = mapped_column(
        Numeric(10, 2),
        nullable=False,
    )

    category_id: Mapped[int] = mapped_column(
        ForeignKey(
            "categories.id",
            name="fk_product_category",
        ),
        nullable=False,
    )

    supplier_id: Mapped[int] = mapped_column(
        ForeignKey(
            "suppliers.id",
            name="fk_product_supplier",
        ),
        nullable=False,
    )

    # --------------------------------------------------
    # Relationships
    # --------------------------------------------------

    category: Mapped["Category"] = relationship(
        back_populates="products",
    )

    supplier: Mapped["Supplier"] = relationship(
        back_populates="products",
    )

    inventory: Mapped["Inventory"] = relationship(
        back_populates="product",
        uselist=False,
        cascade="all, delete-orphan",
    )

    order_items: Mapped[list["OrderItem"]] = relationship(
        back_populates="product",
        cascade="all, delete-orphan",
    )

    # --------------------------------------------------
    # Indexes
    # --------------------------------------------------

    __table_args__ = (
        Index("idx_product_code", "product_code"),
        Index("idx_product_name", "product_name"),
        Index("idx_product_category", "category_id"),
        Index("idx_product_supplier", "supplier_id"),
    )

    # --------------------------------------------------
    # Representation
    # --------------------------------------------------

    def __repr__(self) -> str:
        return (
            f"Product("
            f"id={self.id}, "
            f"product_code='{self.product_code}', "
            f"product_name='{self.product_name}')"
        )