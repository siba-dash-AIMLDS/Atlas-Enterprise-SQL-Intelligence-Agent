"""
=========================================================
Enterprise AI Framework

Inventory Service

Business logic layer for Inventory operations.

Author : Siba Prasad Dash
Version : 1.0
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

        inventory = Inventory(
            **inventory_data.model_dump()
        )

        self.uow.inventory.add(inventory)

        self.uow.commit()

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
            self.uow.inventory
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
    # Product Inventory
    # =====================================================

    def get_product_inventory(
        self,
        product_id: int,
    ) -> InventoryResponse:

        inventory = (
            self.uow.inventory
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
    # Update Inventory
    # =====================================================

    def update_inventory(
        self,
        inventory_id: int,
        inventory_data: InventoryUpdate,
    ) -> InventoryResponse:

        inventory = (
            self.uow.inventory
            .get_by_inventory_id(
                inventory_id
            )
        )

        if inventory is None:
            raise ValueError(
                "Inventory not found."
            )

        update_data = (
            inventory_data.model_dump(
                exclude_unset=True
            )
        )

        for field, value in update_data.items():

            setattr(
                inventory,
                field,
                value,
            )

        self.uow.inventory.update(
            inventory
        )

        self.uow.commit()

        return InventoryResponse.model_validate(
            inventory
        )

    # =====================================================
    # Stock Operations
    # =====================================================

    def increase_stock(
        self,
        product_id: int,
        quantity: int,
    ):

        inventory = (
            self.uow.inventory
            .get_by_product(
                product_id
            )
        )

        if inventory is None:
            raise ValueError(
                "Inventory not found."
            )

        inventory.quantity_in_stock += quantity

        self.uow.inventory.update(
            inventory
        )

        self.uow.commit()

    def reduce_stock(
        self,
        product_id: int,
        quantity: int,
    ):

        inventory = (
            self.uow.inventory
            .get_by_product(
                product_id
            )
        )

        if inventory is None:
            raise ValueError(
                "Inventory not found."
            )

        if inventory.quantity_in_stock < quantity:

            raise ValueError(
                "Insufficient stock."
            )

        inventory.quantity_in_stock -= quantity

        self.uow.inventory.update(
            inventory
        )

        self.uow.commit()

    # =====================================================
    # Reports
    # =====================================================

    def low_stock_products(self):

        return (
            self.uow.inventory
            .low_stock_products()
        )

    def out_of_stock_products(self):

        return (
            self.uow.inventory
            .out_of_stock_products()
        )

    # =====================================================
    # Dashboard
    # =====================================================

    def dashboard_summary(self):

        return (
            self.uow.inventory
            .dashboard_summary()
        )