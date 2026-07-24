"""
=========================================================
Enterprise AI Framework

Inventory Service

Business logic layer for Inventory operations.

Author : Siba Prasad Dash
Project : Atlas Enterprise SQL Intelligence Agent

Responsibilities
----------------
- Inventory business rules
- Validation
- Repository orchestration
- DTO conversion
- Transaction handling
- Logging
=========================================================
"""

from __future__ import annotations

from typing import List

from app.models.inventory import Inventory

from app.schemas.inventory_schema import (
    InventoryCreate,
    InventoryUpdate,
    InventoryResponse,
)

from app.services.base_service import BaseService


class InventoryService(BaseService):
    """
    Inventory Business Service.
    """

    # =====================================================
    # Create Inventory
    # =====================================================

    def create_inventory(
        self,
        inventory_data: InventoryCreate,
    ) -> InventoryResponse:

        self.logger.info(
            "Creating Inventory for Product %s",
            inventory_data.product_id,
        )

        if self.inventory_repo.inventory_exists(
            inventory_data.product_id
        ):

            raise ValueError(
                "Inventory already exists."
            )

        inventory = Inventory(
            **inventory_data.model_dump()
        )

        self.inventory_repo.add(
            inventory
        )

        self.commit()

        return InventoryResponse.model_validate(
            inventory
        )

    # =====================================================
    # Get Inventory
    # =====================================================

    def get_inventory(
        self,
        inventory_id: int,
    ) -> InventoryResponse:

        inventory = (
            self.inventory_repo
            .get_by_inventory_id(
                inventory_id
            )
        )

        if inventory is None:

            raise ValueError(
                "Inventory not found."
            )

        return InventoryResponse.model_validate(
            inventory
        )

    # =====================================================
    # Get Inventory By Product
    # =====================================================

    def get_inventory_by_product(
        self,
        product_id: int,
    ) -> InventoryResponse:

        inventory = (
            self.inventory_repo
            .get_by_product(
                product_id
            )
        )

        if inventory is None:

            raise ValueError(
                "Inventory not found."
            )

        return InventoryResponse.model_validate(
            inventory
        )

    # =====================================================
    # Get All Inventory
    # =====================================================

    def get_all_inventory(
        self,
    ) -> List[InventoryResponse]:

        inventory = (
            self.inventory_repo
            .get_all_inventory()
        )

        return [

            InventoryResponse.model_validate(
                item
            )

            for item in inventory

        ]

    # =====================================================
    # Search Inventory
    # =====================================================

    def search(
        self,
        keyword: str,
    ) -> List[InventoryResponse]:

        inventory = (
            self.inventory_repo.search(
                keyword
            )
        )

        return [

            InventoryResponse.model_validate(
                item
            )

            for item in inventory

        ]
        # =====================================================
    # Update Inventory
    # =====================================================

    def update_inventory(
        self,
        inventory_id: int,
        inventory_data: InventoryUpdate,
    ) -> InventoryResponse:

        inventory = self.require_inventory(
            inventory_id
        )

        update_data = inventory_data.model_dump(
            exclude_unset=True
        )

        for field, value in update_data.items():

            setattr(
                inventory,
                field,
                value,
            )

        self.inventory_repo.update(
            inventory
        )

        self.commit()

        self.logger.info(
            "Inventory updated successfully ID=%s",
            inventory.id,
        )

        return InventoryResponse.model_validate(
            inventory
        )

    # =====================================================
    # Delete Inventory
    # =====================================================

    def delete_inventory(
        self,
        inventory_id: int,
    ) -> bool:

        inventory = self.require_inventory(
            inventory_id
        )

        self.inventory_repo.delete(
            inventory
        )

        self.commit()

        self.logger.info(
            "Inventory deleted successfully ID=%s",
            inventory.id,
        )

        return True

    # =====================================================
    # Increase Stock
    # =====================================================

    def increase_stock(
        self,
        product_id: int,
        quantity: int,
    ) -> InventoryResponse:

        inventory = (
            self.inventory_repo
            .increase_stock(
                product_id,
                quantity,
            )
        )

        self.commit()

        return InventoryResponse.model_validate(
            inventory
        )

    # =====================================================
    # Decrease Stock
    # =====================================================

    def decrease_stock(
        self,
        product_id: int,
        quantity: int,
    ) -> InventoryResponse:

        inventory = (
            self.inventory_repo
            .decrease_stock(
                product_id,
                quantity,
            )
        )

        self.commit()

        return InventoryResponse.model_validate(
            inventory
        )

    # =====================================================
    # Low Stock Products
    # =====================================================

    def low_stock_products(
        self,
    ) -> List[InventoryResponse]:

        inventory = (
            self.inventory_repo
            .low_stock_products()
        )

        return [

            InventoryResponse.model_validate(
                item
            )

            for item in inventory

        ]

    # =====================================================
    # Out Of Stock Products
    # =====================================================

    def out_of_stock_products(
        self,
    ) -> List[InventoryResponse]:

        inventory = (
            self.inventory_repo
            .out_of_stock_products()
        )

        return [

            InventoryResponse.model_validate(
                item
            )

            for item in inventory

        ]

    # =====================================================
    # Reorder Products
    # =====================================================

    def reorder_products(
        self,
    ) -> List[InventoryResponse]:

        inventory = (
            self.inventory_repo
            .reorder_products()
        )

        return [

            InventoryResponse.model_validate(
                item
            )

            for item in inventory

        ]

    # =====================================================
    # Dashboard Summary
    # =====================================================

    def dashboard_summary(
        self,
    ) -> dict:

        return (
            self.inventory_repo
            .dashboard_summary()
        )
        # =====================================================
    # Statistics
    # =====================================================

    def total_inventory(
        self,
    ) -> int:
        """
        Total Inventory Records.
        """

        return (
            self.inventory_repo
            .total_inventory()
        )

    def total_stock(
        self,
    ) -> int:
        """
        Total Quantity In Stock.
        """

        return (
            self.inventory_repo
            .total_stock()
        )

    def total_low_stock(
        self,
    ) -> int:
        """
        Total Low Stock Products.
        """

        return (
            self.inventory_repo
            .total_low_stock()
        )

    def total_out_of_stock(
        self,
    ) -> int:
        """
        Total Out Of Stock Products.
        """

        return (
            self.inventory_repo
            .total_out_of_stock()
        )

    def inventory_statistics(
        self,
    ) -> dict:
        """
        Inventory Statistics.
        """

        return (
            self.inventory_repo
            .inventory_statistics()
        )

    # =====================================================
    # Compatibility Wrappers
    # =====================================================

    def by_product(
        self,
        product_id: int,
    ):

        return self.get_inventory_by_product(
            product_id
        )

    # =====================================================
    # Require Inventory
    # =====================================================

    def require_inventory(
        self,
        inventory_id: int,
    ) -> Inventory:
        """
        Return Inventory or raise exception.
        """

        inventory = (
            self.inventory_repo
            .get_by_inventory_id(
                inventory_id
            )
        )

        if inventory is None:

            raise ValueError(
                f"Inventory {inventory_id} not found."
            )

        return inventory