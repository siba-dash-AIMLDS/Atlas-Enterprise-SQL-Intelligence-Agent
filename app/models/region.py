from __future__ import annotations

from typing import TYPE_CHECKING

from sqlalchemy import Index
from sqlalchemy import String
from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column
from sqlalchemy.orm import relationship

from app.models.base_model import BaseModel

if TYPE_CHECKING:
    from app.models.customer import Customer
    from app.models.employee import Employee
    #from app.models.product import Product

    from typing import TYPE_CHECKING


class Region(BaseModel):
    """
    Geographic Region
    """

    __tablename__ = "regions"

    id: Mapped[int] = mapped_column(
        primary_key=True,
        autoincrement=True,
    )

    region_name: Mapped[str] = mapped_column(
        String(100),
        unique=True,
        nullable=False,
    )

    country: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )

    customers: Mapped[list[Customer]] = relationship(
        back_populates="region",
        cascade="all, delete-orphan",
    )

    employees: Mapped[list[Employee]] = relationship(
        back_populates="region",
        cascade="all, delete-orphan",
    )

    __table_args__ = (
        Index("idx_region_name", "region_name"),
    )

    def __repr__(self):
        return (
            f"Region(id={self.id}, "
            f"region='{self.region_name}')"
        )