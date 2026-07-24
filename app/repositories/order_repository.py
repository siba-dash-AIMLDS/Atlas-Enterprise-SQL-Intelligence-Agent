"""
=========================================================
Enterprise AI Framework

Order Repository

Business operations for Order entity.

Author : Siba Prasad Dash
Project : Atlas Enterprise SQL Intelligence Agent
=========================================================
"""

from __future__ import annotations

from typing import Optional

from sqlalchemy import func
from sqlalchemy import desc

from app.models.order import Order
from app.models.order_item import OrderItem

from app.repositories.base_repository import BaseRepository


class OrderRepository(
    BaseRepository[Order]
):
    """
    Order Repository
    """

    # =====================================================
    # Get Order By ID
    # =====================================================

    def get_by_order_id(
        self,
        order_id: int,
    ) -> Optional[Order]:

        return self.get_by_id(
            Order,
            order_id,
        )

    # =====================================================
    # Get Order By Number
    # =====================================================

    def get_by_order_number(
        self,
        order_number: str,
    ) -> Optional[Order]:

        return (

            self.session.query(Order)

            .filter(
                Order.order_number
                == order_number
            )

            .first()

        )

    # =====================================================
    # Get All Orders
    # =====================================================

    def get_all_orders(
        self,
    ):

        return (

            self.session.query(Order)

            .order_by(
                desc(Order.order_date)
            )

            .all()

        )

    # =====================================================
    # Orders By Customer
    # =====================================================

    def get_orders_by_customer(
        self,
        customer_id: int,
    ):

        return (

            self.session.query(Order)

            .filter(
                Order.customer_id
                == customer_id
            )

            .order_by(
                desc(Order.order_date)
            )

            .all()

        )

    # =====================================================
    # Orders By Employee
    # =====================================================

    def get_orders_by_employee(
        self,
        employee_id: int,
    ):

        return (

            self.session.query(Order)

            .filter(
                Order.employee_id
                == employee_id
            )

            .order_by(
                desc(Order.order_date)
            )

            .all()

        )

    # =====================================================
    # Orders By Status
    # =====================================================

    def get_orders_by_status(
        self,
        order_status,
    ):

        return (

            self.session.query(Order)

            .filter(
                Order.order_status
                == order_status
            )

            .order_by(
                desc(Order.order_date)
            )

            .all()

        )
        # =====================================================
    # Add Order Item
    # =====================================================

    def add_order_item(
        self,
        order_id: int,
        product_id: int,
        quantity: int,
        unit_price,
        line_total,
    ):

        order_item = OrderItem(

            order_id=order_id,

            product_id=product_id,

            quantity=quantity,

            unit_price=unit_price,

            line_total=line_total,

        )

        self.session.add(
            order_item
        )

        return order_item

    # =====================================================
    # Get Order Items
    # =====================================================

    def get_order_items(
        self,
        order_id: int,
    ):

        return (

            self.session.query(
                OrderItem
            )

            .filter(
                OrderItem.order_id
                == order_id
            )

            .all()

        )

    # =====================================================
    # Total Orders
    # =====================================================

    def total_orders(
        self,
    ) -> int:

        return (

            self.session.query(
                func.count(Order.id)
            )

            .scalar()

        )

    # =====================================================
    # Pending Orders
    # =====================================================

    def pending_orders(
        self,
    ) -> int:

        return (

            self.session.query(
                func.count(Order.id)
            )

            .filter(
                Order.order_status == "Pending"
            )

            .scalar()

        )

    # =====================================================
    # Completed Orders
    # =====================================================

    def completed_orders(
        self,
    ) -> int:

        return (

            self.session.query(
                func.count(Order.id)
            )

            .filter(
                Order.order_status == "Completed"
            )

            .scalar()

        )

    # =====================================================
    # Cancelled Orders
    # =====================================================

    def cancelled_orders(
        self,
    ) -> int:

        return (

            self.session.query(
                func.count(Order.id)
            )

            .filter(
                Order.order_status == "Cancelled"
            )

            .scalar()

        )

    # =====================================================
    # Total Revenue
    # =====================================================

    def total_revenue(
        self,
    ):

        value = (

            self.session.query(

                func.sum(
                    Order.total_amount
                )

            )

            .scalar()

        )

        return float(
            value or 0
        )
        # =====================================================
    # Orders Per Customer
    # =====================================================

    def orders_per_customer(
        self,
    ):

        rows = (

            self.session.query(

                Order.customer_id,

                func.count(
                    Order.id
                ).label("count"),

            )

            .group_by(
                Order.customer_id
            )

            .order_by(
                Order.customer_id
            )

            .all()

        )

        return [

            {

                "customer_id":
                    row.customer_id,

                "count":
                    row.count,

            }

            for row in rows

        ]

    # =====================================================
    # Orders Per Employee
    # =====================================================

    def orders_per_employee(
        self,
    ):

        rows = (

            self.session.query(

                Order.employee_id,

                func.count(
                    Order.id
                ).label("count"),

            )

            .group_by(
                Order.employee_id
            )

            .order_by(
                Order.employee_id
            )

            .all()

        )

        return [

            {

                "employee_id":
                    row.employee_id,

                "count":
                    row.count,

            }

            for row in rows

        ]

    # =====================================================
    # Sales By Month
    # =====================================================

    def sales_by_month(
        self,
    ):

        rows = (

            self.session.query(

                func.strftime(
                    "%Y-%m",
                    Order.order_date,
                ).label("month"),

                func.sum(
                    Order.total_amount
                ).label("sales"),

            )

            .group_by("month")

            .order_by("month")

            .all()

        )

        return [

            {

                "month":
                    row.month,

                "sales":
                    float(row.sales or 0),

            }

            for row in rows

        ]

    # =====================================================
    # Top Products
    # =====================================================

    def top_products(
        self,
    ):

        rows = (

            self.session.query(

                OrderItem.product_id,

                func.sum(
                    OrderItem.quantity
                ).label("quantity"),

            )

            .group_by(
                OrderItem.product_id
            )

            .order_by(
                func.sum(
                    OrderItem.quantity
                ).desc()
            )

            .limit(10)

            .all()

        )

        return [

            {

                "product_id":
                    row.product_id,

                "quantity":
                    row.quantity,

            }

            for row in rows

        ]

    # =====================================================
    # Dashboard Summary
    # =====================================================

    def dashboard_summary(
        self,
    ) -> dict:

        return {

            "total_orders":
                self.total_orders(),

            "pending_orders":
                self.pending_orders(),

            "completed_orders":
                self.completed_orders(),

            "cancelled_orders":
                self.cancelled_orders(),

            "total_revenue":
                self.total_revenue(),

        }

    # =====================================================
    # Order Exists
    # =====================================================

    def order_exists(
        self,
        order_number: str,
    ) -> bool:

        return (

            self.get_by_order_number(
                order_number
            )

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
                "OrderRepository",

            "status":
                "Healthy",

            "records":
                self.total_orders(),

        }