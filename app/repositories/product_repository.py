"""
=========================================================
Enterprise AI Framework

Product Repository

Business operations for Product entity.

Author : Siba Prasad Dash
Project : Atlas Enterprise SQL Intelligence Agent
=========================================================
"""

from __future__ import annotations

from decimal import Decimal
from typing import Optional

from sqlalchemy import func
from sqlalchemy import or_

from app.models.inventory import Inventory
from app.models.product import Product

from app.repositories.base_repository import BaseRepository


class ProductRepository(
    BaseRepository[Product]
):
    """
    Product Repository
    """

    # =====================================================
    # Get Product By ID
    # =====================================================

    def get_by_product_id(
        self,
        product_id: int,
    ) -> Optional[Product]:

        return self.get_by_id(
            Product,
            product_id,
        )

    # =====================================================
    # Get Product By Code
    # =====================================================

    def get_by_product_code(
        self,
        product_code: str,
    ) -> Optional[Product]:

        return (

            self.session.query(Product)

            .filter(
                Product.product_code
                == product_code
            )

            .first()

        )

    # =====================================================
    # Get All Products
    # =====================================================

    def get_all_products(
        self,
    ):

        return (

            self.session.query(Product)

            .order_by(
                Product.product_name
            )

            .all()

        )

    # =====================================================
    # Search
    # =====================================================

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

    # =====================================================
    # Products By Category
    # =====================================================

    def by_category(
        self,
        category_id: int,
    ):

        return (

            self.session.query(Product)

            .filter(
                Product.category_id
                == category_id
            )

            .all()

        )

    # =====================================================
    # Products By Supplier
    # =====================================================

    def by_supplier(
        self,
        supplier_id: int,
    ):

        return (

            self.session.query(Product)

            .filter(
                Product.supplier_id
                == supplier_id
            )

            .all()

        )
        # =====================================================
    # Low Stock Products
    # =====================================================

    def low_stock_products(
        self,
        threshold: int = 10,
    ):

        return (

            self.session.query(Product)

            .join(
                Inventory,
                Inventory.product_id == Product.id,
            )

            .filter(
                Inventory.quantity <= threshold
            )

            .order_by(
                Inventory.quantity
            )

            .all()

        )

    # =====================================================
    # Out Of Stock Products
    # =====================================================

    def out_of_stock_products(
        self,
    ):

        return (

            self.session.query(Product)

            .join(
                Inventory,
                Inventory.product_id == Product.id,
            )

            .filter(
                Inventory.quantity == 0
            )

            .all()

        )

    # =====================================================
    # Total Products
    # =====================================================

    def total_products(
        self,
    ) -> int:

        return (

            self.session.query(
                func.count(Product.id)
            )

            .scalar()

        )

    # =====================================================
    # Products Per Category
    # =====================================================

    def products_per_category(
        self,
    ):

        rows = (

            self.session.query(

                Product.category_id,

                func.count(Product.id).label("count"),

            )

            .group_by(
                Product.category_id
            )

            .order_by(
                Product.category_id
            )

            .all()

        )

        return [

            {

                "category_id": row.category_id,

                "count": row.count,

            }

            for row in rows

        ]

    # =====================================================
    # Products Per Supplier
    # =====================================================

    def products_per_supplier(
        self,
    ):

        rows = (

            self.session.query(

                Product.supplier_id,

                func.count(Product.id).label("count"),

            )

            .group_by(
                Product.supplier_id
            )

            .order_by(
                Product.supplier_id
            )

            .all()

        )

        return [

            {

                "supplier_id": row.supplier_id,

                "count": row.count,

            }

            for row in rows

        ]

    # =====================================================
    # Inventory Value
    # =====================================================

    def inventory_value(
        self,
    ):

        value = (

            self.session.query(

                func.sum(

                    Product.unit_price *

                    Inventory.quantity

                )

            )

            .join(
                Inventory,
                Inventory.product_id == Product.id,
            )

            .scalar()

        )

        return float(value or 0)
        # =====================================================
    # Dashboard Summary
    # =====================================================

    def dashboard_summary(
        self,
    ) -> dict:
        """
        Product Dashboard Summary.
        """

        return {

            "total_products":
                self.total_products(),

            "low_stock_products":
                len(
                    self.low_stock_products()
                ),

            "out_of_stock_products":
                len(
                    self.out_of_stock_products()
                ),

            "inventory_value":
                self.inventory_value(),

            "categories":
                len(
                    self.products_per_category()
                ),

            "suppliers":
                len(
                    self.products_per_supplier()
                ),

        }

    # =====================================================
    # Product Exists
    # =====================================================

    def product_exists(
        self,
        product_code: str,
    ) -> bool:
        """
        Check whether Product Code exists.
        """

        return (

            self.get_by_product_code(
                product_code
            )

            is not None

        )

    # =====================================================
    # Category Exists
    # =====================================================

    def category_exists(
        self,
        category_id: int,
    ) -> bool:
        """
        Validate Category.
        """

        from app.models.category import Category

        return (

            self.session.query(Category)

            .filter(
                Category.id == category_id
            )

            .first()

            is not None

        )

    # =====================================================
    # Supplier Exists
    # =====================================================

    def supplier_exists(
        self,
        supplier_id: int,
    ) -> bool:
        """
        Validate Supplier.
        """

        from app.models.supplier import Supplier

        return (

            self.session.query(Supplier)

            .filter(
                Supplier.id == supplier_id
            )

            .first()

            is not None

        )

    # =====================================================
    # Repository Health
    # =====================================================

    def repository_health(
        self,
    ) -> dict:

        return {

            "repository":
                "ProductRepository",

            "status":
                "Healthy",

            "records":
                self.total_products(),

        }