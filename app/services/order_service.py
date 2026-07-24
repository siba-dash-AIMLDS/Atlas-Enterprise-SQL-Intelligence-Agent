"""
=========================================================
Enterprise AI Framework

Order Service

Business Logic Layer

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
    OrderUpdate,
)

from app.services.base_service import BaseService


class OrderService(BaseService):
    """
    Enterprise Order Service
    """

    # =====================================================
    # Validation Helpers
    # =====================================================

    def require_order(
        self,
        order_id: int,
    ) -> Order:

        order = (
            self.order_repo
            .get_by_order_id(
                order_id
            )
        )

        if order is None:

            raise ValueError(
                f"Order {order_id} not found."
            )

        return order

    def validate_customer(
        self,
        customer_id: int,
    ):

        return self.require_customer(
            customer_id
        )

    def validate_employee(
        self,
        employee_id: int,
    ):

        return self.require_employee(
            employee_id
        )

    def validate_product(
        self,
        product_id: int,
    ):

        return self.require_product(
            product_id
        )

    def validate_inventory(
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

            product = self.validate_product(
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

        inventory = self.validate_inventory(
            product_id
        )

        if (

            inventory.quantity_in_stock
            < quantity

        ):

            raise ValueError(

                f"Insufficient inventory for Product {product_id}"

            )

        return inventory
        # =====================================================
    # Create Order
    # =====================================================

    def create_order(
        self,
        order_data: OrderCreate,
    ) -> OrderResponse:

        self.logger.info(
            "Creating Order %s",
            order_data.order_number,
        )

        if self.order_repo.order_exists(
            order_data.order_number
        ):

            raise ValueError(
                "Order number already exists."
            )

        customer = self.validate_customer(
            order_data.customer_id
        )

        employee = self.validate_employee(
            order_data.employee_id
        )

        total_amount = self.calculate_order_total(
            order_data.items
        )

        order = Order(

            order_number=order_data.order_number,

            order_date=order_data.order_date,

            customer_id=customer.id,

            employee_id=employee.id,

            order_status=order_data.order_status,

            total_amount=total_amount,

        )

        self.order_repo.add(
            order
        )

        self.session.flush()

        self.create_order_items(

            order,

            order_data.items,

        )

        self.commit()

        self.logger.info(
            "Order %s created successfully.",
            order.order_number,
        )

        return OrderResponse.model_validate(
            order
        )

    # =====================================================
    # Create Order Items
    # =====================================================

    def create_order_items(
        self,
        order: Order,
        items,
    ):

        for item in items:

            product = self.validate_product(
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
    # Reduce Inventory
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

    # =====================================================
    # Restore Inventory
    # =====================================================

    def restore_inventory(
        self,
        product_id: int,
        quantity: int,
    ):

        inventory = self.validate_inventory(
            product_id
        )

        inventory.quantity_in_stock += quantity

        self.inventory_repo.update(
            inventory
        )

    # =====================================================
    # Update Status
    # =====================================================

    def update_status(
        self,
        order_id: int,
        order_status,
    ) -> OrderResponse:

        order = self.require_order(
            order_id
        )

        order.order_status = order_status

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

        order.order_status = "Cancelled"

        self.order_repo.update(
            order
        )

        self.commit()

        self.logger.info(
            "Order %s cancelled.",
            order.order_number,
        )
        # =====================================================
    # Get Order
    # =====================================================

    def get_order(
        self,
        order_id: int,
    ) -> OrderResponse:

        order = self.require_order(
            order_id
        )

        return OrderResponse.model_validate(
            order
        )

    # =====================================================
    # Get All Orders
    # =====================================================

    def get_all_orders(
        self,
    ) -> list[OrderResponse]:

        orders = (
            self.order_repo
            .get_all_orders()
        )

        return [

            OrderResponse.model_validate(
                order
            )

            for order in orders

        ]

    # =====================================================
    # Orders By Customer
    # =====================================================

    def get_orders_by_customer(
        self,
        customer_id: int,
    ) -> list[OrderResponse]:

        self.validate_customer(
            customer_id
        )

        orders = (
            self.order_repo
            .get_orders_by_customer(
                customer_id
            )
        )

        return [

            OrderResponse.model_validate(
                order
            )

            for order in orders

        ]

    # =====================================================
    # Orders By Employee
    # =====================================================

    def get_orders_by_employee(
        self,
        employee_id: int,
    ) -> list[OrderResponse]:

        self.validate_employee(
            employee_id
        )

        orders = (
            self.order_repo
            .get_orders_by_employee(
                employee_id
            )
        )

        return [

            OrderResponse.model_validate(
                order
            )

            for order in orders

        ]

    # =====================================================
    # Orders By Status
    # =====================================================

    def get_orders_by_status(
        self,
        order_status,
    ) -> list[OrderResponse]:

        orders = (
            self.order_repo
            .get_orders_by_status(
                order_status
            )
        )

        return [

            OrderResponse.model_validate(
                order
            )

            for order in orders

        ]

    # =====================================================
    # Dashboard Summary
    # =====================================================

    def dashboard_summary(
        self,
    ) -> dict:

        return (
            self.order_repo
            .dashboard_summary()
        )

    # =====================================================
    # Analytics Summary
    # =====================================================

    def analytics_summary(
        self,
    ) -> dict:

        return {

            "orders_per_customer":
                self.order_repo.orders_per_customer(),

            "orders_per_employee":
                self.order_repo.orders_per_employee(),

            "sales_by_month":
                self.order_repo.sales_by_month(),

            "top_products":
                self.order_repo.top_products(),

        }
        # =====================================================
    # Get Order
    # =====================================================

    def get_order(
        self,
        order_id: int,
    ) -> OrderResponse:

        order = self.require_order(
            order_id
        )

        return OrderResponse.model_validate(
            order
        )

    # =====================================================
    # Get All Orders
    # =====================================================

    def get_all_orders(
        self,
    ) -> list[OrderResponse]:

        orders = (
            self.order_repo
            .get_all_orders()
        )

        return [

            OrderResponse.model_validate(
                order
            )

            for order in orders

        ]

    # =====================================================
    # Orders By Customer
    # =====================================================

    def get_orders_by_customer(
        self,
        customer_id: int,
    ) -> list[OrderResponse]:

        self.validate_customer(
            customer_id
        )

        orders = (
            self.order_repo
            .get_orders_by_customer(
                customer_id
            )
        )

        return [

            OrderResponse.model_validate(
                order
            )

            for order in orders

        ]

    # =====================================================
    # Orders By Employee
    # =====================================================

    def get_orders_by_employee(
        self,
        employee_id: int,
    ) -> list[OrderResponse]:

        self.validate_employee(
            employee_id
        )

        orders = (
            self.order_repo
            .get_orders_by_employee(
                employee_id
            )
        )

        return [

            OrderResponse.model_validate(
                order
            )

            for order in orders

        ]

    # =====================================================
    # Orders By Status
    # =====================================================

    def get_orders_by_status(
        self,
        order_status,
    ) -> list[OrderResponse]:

        orders = (
            self.order_repo
            .get_orders_by_status(
                order_status
            )
        )

        return [

            OrderResponse.model_validate(
                order
            )

            for order in orders

        ]

    # =====================================================
    # Dashboard Summary
    # =====================================================

    def dashboard_summary(
        self,
    ) -> dict:

        return (
            self.order_repo
            .dashboard_summary()
        )

    # =====================================================
    # Analytics Summary
    # =====================================================

    def analytics_summary(
        self,
    ) -> dict:

        return {

            "orders_per_customer":
                self.order_repo.orders_per_customer(),

            "orders_per_employee":
                self.order_repo.orders_per_employee(),

            "sales_by_month":
                self.order_repo.sales_by_month(),

            "top_products":
                self.order_repo.top_products(),

        }
    # =====================================================
# Update Order
# =====================================================

def update_order(
    self,
    order_id: int,
    order_data: OrderUpdate,
) -> OrderResponse:

    order = self.require_order(
        order_id
    )

    update_data = order_data.model_dump(
        exclude_unset=True
    )

    for field, value in update_data.items():

        setattr(
            order,
            field,
            value,
        )

    self.order_repo.update(
        order
    )

    self.commit()

    return OrderResponse.model_validate(
        order
    )

		