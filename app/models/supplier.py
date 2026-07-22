from __future__ import annotations

from typing import TYPE_CHECKING

from sqlalchemy import Index
from sqlalchemy import String
from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column
from sqlalchemy.orm import relationship

from app.models.base_model import BaseModel

if TYPE_CHECKING:
    #from app.models.customer import Customer
    #from app.models.employee import Employee
    from app.models.product import Product


class Supplier(BaseModel):

    __tablename__ = "suppliers"

    id: Mapped[int] = mapped_column(
        primary_key=True,
        autoincrement=True,
    )

    supplier_name: Mapped[str] = mapped_column(
        String(150),
        nullable=False,
    )

    contact_name: Mapped[str | None] = mapped_column(
        String(100),
        nullable=True,
    )

    email: Mapped[str | None] = mapped_column(
        String(150),
        unique=True,
        nullable=True,
    )

    phone: Mapped[str | None] = mapped_column(
        String(30),
        nullable=True,
    )

    city: Mapped[str | None] = mapped_column(
        String(100),
        nullable=True,
    )

    country: Mapped[str | None] = mapped_column(
        String(100),
        nullable=True,
    )

    products: Mapped[list[Product]] = relationship(
        back_populates="supplier",
        cascade="all, delete-orphan",
    )

    __table_args__ = (
        Index("idx_supplier_name", "supplier_name"),
        Index("idx_supplier_email", "email"),
    )

    def __repr__(self):
        return (
            f"Supplier(id={self.id}, "
            f"name='{self.supplier_name}')"
        )