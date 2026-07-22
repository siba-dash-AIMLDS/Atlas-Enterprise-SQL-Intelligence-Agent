"""
=============================================================
Enterprise AI Framework
Product Repository
=============================================================

Business operations for Product entity.

Author  : Siba Prasad Dash
Version : 1.0
=============================================================
"""

from __future__ import annotations

from typing import Optional

from sqlalchemy import func
from sqlalchemy import or_

from app.models.inventory import Inventory
from app.models.product import Product
from app.repositories.base_repository import BaseRepository


class ProductRepository(BaseRepository[Product]):
    """
    Product Repository
    """

    # --------------------------------------------------
    # Retrieval
    # --------------------------------------------------

    def get_by_product_id(
        self,
        product_id: int,
    ) -> Optional[Product]:

        return self.get_by_id(
            Product,
            product_id,
        )

    def get_by_product_code(
        self,
        product_code: str,
    ) -> Optional[Product]:

        return (
            self.session.query(Product)
            .filter(
                Product.product_code == product_code
            )
            .first()
        )

    def get_all_products(self):

        return (
            self.session.query(Product)
            .order_by(Product.product_name)
            .all()
        )

    # --------------------------------------------------
    # Search
    # --------------------------------------------------

    def search(
        self,
        keyword: str,
    ):

        pattern = f"%{keyword}%"

        return (
            self.session.query(Product)
            .filter(
                or_(
                    Product.product_name.ilike(pattern),
                    Product.product_code.ilike(pattern),
                    Product.description.ilike(pattern),
                )
            )
            .all()
        )

    # --------------------------------------------------
    # Filters
    # --------------------------------------------------

    def by_category(
        self,
        category_id: int,
    ):

        return (
            self.session.query(Product)
            .filter(
                Product.category_id == category_id
            )
            .all()
        )

    def by_supplier(
        self,
        supplier_id: int,
    ):

        return (
            self.session.query(Product)
            .filter(
                Product.supplier_id == supplier_id
            )
            .all()
        )

    # --------------------------------------------------
    # Inventory
    # --------------------------------------------------

    def low_stock_products(self):

        return (
            self.session.query(
                Inventory
            )
            .filter(
                Inventory.quantity_in_stock <=
                Inventory.reorder_level
            )
            .all()
        )

    def out_of_stock_products(self):

        return (
            self.session.query(
                Inventory
            )
            .filter(
                Inventory.quantity_in_stock == 0
            )
            .all()
        )

    def inventory_value(self):

        rows = (
            self.session.query(
                Product.unit_price,
                Inventory.quantity_in_stock,
            )
            .join(
                Inventory,
                Product.id == Inventory.product_id,
            )
            .all()
        )

        total = 0

        for price, qty in rows:
            total += price * qty

        return total

    # --------------------------------------------------
    # Statistics
    # --------------------------------------------------

    def total_products(self):

        return (
            self.session.query(
                func.count(Product.id)
            )
            .scalar()
        )

    def products_per_category(self):

        return (
            self.session.query(
                Product.category_id,
                func.count(Product.id),
            )
            .group_by(Product.category_id)
            .all()
        )

    def products_per_supplier(self):

        return (
            self.session.query(
                Product.supplier_id,
                func.count(Product.id),
            )
            .group_by(Product.supplier_id)
            .all()
        )

    # --------------------------------------------------
    # Dashboard
    # --------------------------------------------------

    def dashboard_summary(self):

        return {

            "products":
                self.total_products(),

            "inventory_value":
                self.inventory_value(),

            "low_stock":
                len(
                    self.low_stock_products()
                ),

            "out_of_stock":
                len(
                    self.out_of_stock_products()
                ),
        }
    # --------------------------------------------------
    # Validation
    # --------------------------------------------------

    def product_exists(
        self,
        product_code: str,
    ) -> bool:

        return (
            self.get_by_product_code(
                product_code
            )
            is not None
        )