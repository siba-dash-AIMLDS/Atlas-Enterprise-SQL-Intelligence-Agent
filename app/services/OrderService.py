"""
=========================================================
Enterprise AI Framework

Order Service

Business Logic Layer

Responsible for complete Order Processing.

Author : Siba Prasad Dash
Project : Atlas Enterprise SQL Intelligence Agent
=========================================================
"""

from __future__ import annotations

from decimal import Decimal

from app.models.order import Order
from app.schemas.order_schema import (
    OrderCreate,
    OrderResponse,
)

from app.services.base_service import BaseService


class OrderService(BaseService):
    """
    Enterprise Order Service

    Responsibilities

    • Order Creation
    • Inventory Validation
    • Order Calculation
    • Payment Initiation
    • Analytics Support
    """

    # =====================================================
    # Validation
    # =====================================================

    def _validate_customer(
        self,
        customer_id: int,
    ):

        return self.require_customer(
            customer_id
        )

    def _validate_employee(
        self,
        employee_id: int,
    ):

        return self.require_employee(
            employee_id
        )

    def _validate_product(
        self,
        product_id: int,
    ):

        return self.require_product(
            product_id
        )

    def _validate_inventory(
        self,
        product_id: int,
    ):

        return self.require_inventory(
            product_id
        )

    # =====================================================
    # Calculation Helpers
    # =====================================================

    @staticmethod
    def calculate_line_total(
        quantity: int,
        unit_price: Decimal,
    ) -> Decimal:

        return quantity * unit_price

    def calculate_order_total(
        self,
        items,
    ) -> Decimal:

        total = Decimal("0.00")

        for item in items:

            product = self._validate_product(
                item.product_id
            )

            total += self.calculate_line_total(
                item.quantity,
                product.unit_price,
            )

        return total

    # =====================================================
    # Inventory Validation
    # =====================================================

    def validate_stock(
        self,
        product_id: int,
        quantity: int,
    ):

        inventory = self._validate_inventory(
            product_id
        )

        if inventory.quantity_in_stock < quantity:

            raise ValueError(
                f"Insufficient inventory for Product {product_id}"
            )

        return inventory

    # =====================================================
    # Helper Methods
    # =====================================================

    def reduce_inventory(
        self,
        product_id: int,
        quantity: int,
    ):

        inventory = self.validate_stock(
            product_id,
            quantity,
        )

        inventory.quantity_in_stock -= quantity

        self.inventory_repo.update(
            inventory
        )

    def restore_inventory(
        self,
        product_id: int,
        quantity: int,
    ):

        inventory = self._validate_inventory(
            product_id
        )

        inventory.quantity_in_stock += quantity

        self.inventory_repo.update(
            inventory
        )
        # =====================================================
# Order Creation
# =====================================================

def create_order(
    self,
    order_data: OrderCreate,
) -> OrderResponse:
    """
    Create a complete customer order.

    Workflow

    1. Validate Customer
    2. Validate Employee
    3. Validate Products
    4. Validate Inventory
    5. Calculate Total
    6. Create Order
    7. Create Order Items
    8. Reduce Inventory
    9. Commit Transaction
    """

    # ---------------------------------------------
    # Validate Customer
    # ---------------------------------------------

    customer = self.require_customer(
        order_data.customer_id
    )

    # ---------------------------------------------
    # Validate Employee
    # ---------------------------------------------

    employee = self.require_employee(
        order_data.employee_id
    )

    # ---------------------------------------------
    # Calculate Total
    # ---------------------------------------------

    total_amount = self.calculate_order_total(
        order_data.items
    )

    # ---------------------------------------------
    # Create Order Header
    # ---------------------------------------------

    order = Order(

        customer_id=customer.id,

        employee_id=employee.id,

        order_date=order_data.order_date,

        status=order_data.status,

        total_amount=total_amount,

    )

    self.order_repo.add(order)

    # ---------------------------------------------
    # Create Order Items
    # ---------------------------------------------

    self.create_order_items(
        order,
        order_data.items,
    )

    # ---------------------------------------------
    # Commit
    # ---------------------------------------------

    self.commit()

    self.info(
        "Order %s created successfully.",
        order.id,
    )

    return OrderResponse.model_validate(
        order
    )
# =====================================================
# Order Items
# =====================================================

def create_order_items(
    self,
    order: Order,
    items,
):

    for item in items:

        product = self.require_product(
            item.product_id
        )

        inventory = self.validate_stock(
            item.product_id,
            item.quantity,
        )

        line_total = (
            self.calculate_line_total(
                item.quantity,
                product.unit_price,
            )
        )

        self.order_repo.add_order_item(

            order_id=order.id,

            product_id=product.id,

            quantity=item.quantity,

            unit_price=product.unit_price,

            line_total=line_total,

        )

        inventory.quantity_in_stock -= (
            item.quantity
        )

        self.inventory_repo.update(
            inventory
        )
    # =====================================================
# Order Status
# =====================================================

def update_status(
    self,
    order_id: int,
    status,
):

    order = self.require_order(
        order_id
    )

    order.status = status

    self.order_repo.update(
        order
    )

    self.commit()

    return OrderResponse.model_validate(
        order
    )
    # =====================================================
# Cancel Order
# =====================================================

def cancel_order(
    self,
    order_id: int,
):

    order = self.require_order(
        order_id
    )

    items = self.order_repo.get_order_items(
        order.id
    )

    for item in items:

        self.restore_inventory(

            item.product_id,

            item.quantity,

        )

    order.status = "Cancelled"

    self.order_repo.update(
        order
    )

    self.commit()

    self.info(
        "Order %s cancelled.",
        order.id,
    )