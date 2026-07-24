"""
=========================================================
Enterprise AI Framework

Inventory Repository

Business operations for Inventory entity.

Author : Siba Prasad Dash
Project : Atlas Enterprise SQL Intelligence Agent
=========================================================
"""

from __future__ import annotations

from typing import Optional

from sqlalchemy import func
from sqlalchemy import or_

from app.models.inventory import Inventory
from app.repositories.base_repository import BaseRepository


class InventoryRepository(
    BaseRepository[Inventory]
):
    """
    Inventory Repository.
    """

    # =====================================================
    # Get Inventory By ID
    # =====================================================

    def get_by_inventory_id(
        self,
        inventory_id: int,
    ) -> Optional[Inventory]:

        return self.get_by_id(
            Inventory,
            inventory_id,
        )

    # =====================================================
    # Get Inventory By Product
    # =====================================================

    def get_by_product(
        self,
        product_id: int,
    ) -> Optional[Inventory]:

        return (

            self.session.query(Inventory)

            .filter(
                Inventory.product_id == product_id
            )

            .first()

        )

    # =====================================================
    # Get All Inventory
    # =====================================================

    def get_all_inventory(
        self,
    ):

        return (

            self.session.query(Inventory)

            .order_by(
                Inventory.product_id
            )

            .all()

        )

    # =====================================================
    # Search Inventory
    # =====================================================

    def search(
        self,
        keyword: str,
    ):

        pattern = f"%{keyword}%"

        return (

            self.session.query(Inventory)

            .filter(

                or_(

                    Inventory.product_id.cast(str).ilike(pattern),

                )

            )

            .all()

        )

    # =====================================================
    # Low Stock Products
    # =====================================================

    def low_stock_products(
        self,
    ):

        return (

            self.session.query(Inventory)

            .filter(

                Inventory.quantity_in_stock
                <=
                Inventory.reorder_level

            )

            .order_by(
                Inventory.quantity_in_stock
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

            self.session.query(Inventory)

            .filter(
                Inventory.quantity_in_stock == 0
            )

            .all()

        )

    # =====================================================
    # Reorder Products
    # =====================================================

    def reorder_products(
        self,
    ):

        return (

            self.session.query(Inventory)

            .filter(

                Inventory.quantity_in_stock
                <=
                Inventory.reorder_level

            )

            .order_by(
                Inventory.quantity_in_stock
            )

            .all()

        )
        # =====================================================
    # Increase Stock
    # =====================================================

    def increase_stock(
        self,
        product_id: int,
        quantity: int,
    ) -> Inventory:

        inventory = self.get_by_product(
            product_id
        )

        if inventory is None:

            raise ValueError(
                "Inventory not found."
            )

        inventory.quantity_in_stock += quantity

        return self.update(
            inventory
        )

    # =====================================================
    # Decrease Stock
    # =====================================================

    def decrease_stock(
        self,
        product_id: int,
        quantity: int,
    ) -> Inventory:

        inventory = self.get_by_product(
            product_id
        )

        if inventory is None:

            raise ValueError(
                "Inventory not found."
            )

        if inventory.quantity_in_stock < quantity:

            raise ValueError(
                "Insufficient Stock."
            )

        inventory.quantity_in_stock -= quantity

        return self.update(
            inventory
        )

    # =====================================================
    # Total Inventory Records
    # =====================================================

    def total_inventory(
        self,
    ) -> int:

        return (

            self.session.query(
                func.count(
                    Inventory.id
                )
            )

            .scalar()

        )

    # =====================================================
    # Total Stock
    # =====================================================

    def total_stock(
        self,
    ) -> int:

        value = (

            self.session.query(

                func.sum(
                    Inventory.quantity_in_stock
                )

            )

            .scalar()

        )

        return value or 0

    # =====================================================
    # Total Low Stock
    # =====================================================

    def total_low_stock(
        self,
    ) -> int:

        return len(
            self.low_stock_products()
        )

    # =====================================================
    # Total Out Of Stock
    # =====================================================

    def total_out_of_stock(
        self,
    ) -> int:

        return len(
            self.out_of_stock_products()
        )

    # =====================================================
    # Inventory Statistics
    # =====================================================

    def inventory_statistics(
        self,
    ) -> dict:

        return {

            "total_inventory":
                self.total_inventory(),

            "total_stock":
                self.total_stock(),

            "low_stock":
                self.total_low_stock(),

            "out_of_stock":
                self.total_out_of_stock(),

        }
        # =====================================================
    # Dashboard Summary
    # =====================================================

    def dashboard_summary(
        self,
    ) -> dict:
        """
        Inventory Dashboard Summary.
        """

        return {

            "total_inventory":
                self.total_inventory(),

            "total_stock":
                self.total_stock(),

            "low_stock_products":
                self.total_low_stock(),

            "out_of_stock_products":
                self.total_out_of_stock(),

            "reorder_required":
                len(
                    self.reorder_products()
                ),

        }

    # =====================================================
    # Inventory Exists
    # =====================================================

    def inventory_exists(
        self,
        product_id: int,
    ) -> bool:
        """
        Check whether inventory exists for a product.
        """

        return (

            self.get_by_product(
                product_id
            )

            is not None

        )

    # =====================================================
    # Repository Health
    # =====================================================

    def repository_health(
        self,
    ) -> dict:
        """
        Repository health information.
        """

        return {

            "repository":
                "InventoryRepository",

            "status":
                "Healthy",

            "records":
                self.total_inventory(),

        }

    # =====================================================
    # Validation
    # =====================================================

    def validate_stock(
        self,
        product_id: int,
        required_quantity: int,
    ) -> bool:
        """
        Validate stock availability.
        """

        inventory = self.get_by_product(
            product_id
        )

        if inventory is None:

            return False

        return (

            inventory.quantity_in_stock
            >=
            required_quantity

        )