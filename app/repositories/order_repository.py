"""
=============================================================
Enterprise AI Framework
Order Repository
=============================================================

Business Repository for Orders

Supports

✔ Order Retrieval
✔ Customer Analytics
✔ Employee Analytics
✔ Date Filtering
✔ Revenue Queries
✔ Dashboard
✔ Executive KPIs

Author  : Siba Prasad Dash
Version : 1.0

Part 1: Imports, class definition, retrieval methods, search, customer/employee queries.
Part 2: Revenue analytics, status analytics, date-range analytics.
Part 3: Executive KPIs, dashboard methods, utility methods, documentation.

=============================================================
"""

from __future__ import annotations

from datetime import date
from datetime import datetime
from decimal import Decimal
from typing import Optional

from sqlalchemy import and_
from sqlalchemy import desc
from sqlalchemy import func
from sqlalchemy import or_

from app.models.customer import Customer
from app.models.employee import Employee
from app.models.enums import OrderStatus
from app.models.order import Order
from app.repositories.base_repository import BaseRepository


class OrderRepository(BaseRepository[Order]):
    """
    Enterprise Order Repository

    Contains all business logic related to Orders.
    """

    # =====================================================
    # Basic Retrieval
    # =====================================================

    def get_order(
        self,
        order_id: int,
    ) -> Optional[Order]:

        return self.get_by_id(
            Order,
            order_id,
        )

    def get_by_order_number(
        self,
        order_number: str,
    ) -> Optional[Order]:

        return (
            self.session.query(Order)
            .filter(
                Order.order_number == order_number
            )
            .first()
        )

    def get_all_orders(self):

        return (
            self.session.query(Order)
            .order_by(Order.order_date.desc())
            .all()
        )

    # =====================================================
    # Latest / Oldest
    # =====================================================

    def latest_orders(
        self,
        limit: int = 10,
    ):

        return (
            self.session.query(Order)
            .order_by(
                Order.order_date.desc()
            )
            .limit(limit)
            .all()
        )

    def oldest_orders(
        self,
        limit: int = 10,
    ):

        return (
            self.session.query(Order)
            .order_by(
                Order.order_date
            )
            .limit(limit)
            .all()
        )

    # =====================================================
    # Customer Analytics
    # =====================================================

    def orders_by_customer(
        self,
        customer_id: int,
    ):

        return (
            self.session.query(Order)
            .filter(
                Order.customer_id == customer_id
            )
            .all()
        )

    def customer_order_count(
        self,
        customer_id: int,
    ) -> int:

        return (
            self.session.query(
                func.count(Order.id)
            )
            .filter(
                Order.customer_id == customer_id
            )
            .scalar()
        )

    def customer_total_revenue(
        self,
        customer_id: int,
    ) -> Decimal:

        revenue = (
            self.session.query(
                func.sum(
                    Order.total_amount
                )
            )
            .filter(
                Order.customer_id == customer_id
            )
            .scalar()
        )

        return revenue or Decimal("0.00")

    # =====================================================
    # Employee Analytics
    # =====================================================

    def orders_by_employee(
        self,
        employee_id: int,
    ):

        return (
            self.session.query(Order)
            .filter(
                Order.employee_id == employee_id
            )
            .all()
        )

    def employee_order_count(
        self,
        employee_id: int,
    ):

        return (
            self.session.query(
                func.count(Order.id)
            )
            .filter(
                Order.employee_id == employee_id
            )
            .scalar()
        )

    def employee_sales(
        self,
        employee_id: int,
    ):

        total = (
            self.session.query(
                func.sum(
                    Order.total_amount
                )
            )
            .filter(
                Order.employee_id == employee_id
            )
            .scalar()
        )

        return total or Decimal("0.00")

    # =====================================================
    # Search
    # =====================================================

    def search(
        self,
        keyword: str,
    ):

        pattern = f"%{keyword}%"

        return (
            self.session.query(Order)
            .join(Customer)
            .join(Employee)
            .filter(
                or_(

                    Order.order_number.ilike(
                        pattern
                    ),

                    Customer.first_name.ilike(
                        pattern
                    ),

                    Customer.last_name.ilike(
                        pattern
                    ),

                    Employee.first_name.ilike(
                        pattern
                    ),

                    Employee.last_name.ilike(
                        pattern
                    ),
                )
            )
            .all()
        )

    # =====================================================
    # Date Queries
    # =====================================================

    def orders_on_date(
        self,
        order_date: date,
    ):

        return (
            self.session.query(Order)
            .filter(
                func.date(
                    Order.order_date
                ) == order_date
            )
            .all()
        )

    def orders_between_dates(
        self,
        start_date: datetime,
        end_date: datetime,
    ):

        return (
            self.session.query(Order)
            .filter(
                and_(

                    Order.order_date >= start_date,

                    Order.order_date <= end_date,

                )
            )
            .order_by(
                desc(Order.order_date)
            )
            .all()
        )

    # =====================================================
    # Status
    # =====================================================

    def by_status(
        self,
        status: OrderStatus,
    ):

        return (
            self.session.query(Order)
            .filter(
                Order.order_status == status
            )
            .all()
        )

    def completed_orders(self):

        return self.by_status(
            OrderStatus.COMPLETED
        )

    def pending_orders(self):

        return self.by_status(
            OrderStatus.PENDING
        )

    def cancelled_orders(self):

        return self.by_status(
            OrderStatus.CANCELLED
        )

    # =====================================================
    # Statistics
    # =====================================================

    def total_orders(self):

        return (
            self.session.query(
                func.count(Order.id)
            )
            .scalar()
        )

    def total_revenue(self):

        total = (
            self.session.query(
                func.sum(
                    Order.total_amount
                )
            )
            .scalar()
        )

        return total or Decimal("0.00")

    def average_order_value(self):

        avg = (
            self.session.query(
                func.avg(
                    Order.total_amount
                )
            )
            .scalar()
        )

        return avg or Decimal("0.00")

    def maximum_order_value(self):

        return (
            self.session.query(
                func.max(
                    Order.total_amount
                )
            )
            .scalar()
        )

    def minimum_order_value(self):

        return (
            self.session.query(
                func.min(
                    Order.total_amount
                )
            )
            .scalar()
        )

    # Part 2 (Business Intelligence) 
    # =====================================================
    # Revenue Analytics
    # =====================================================

    def revenue_by_customer(self):

        return (
            self.session.query(
                Customer.customer_code,
                Customer.first_name,
                Customer.last_name,
                func.count(Order.id).label("orders"),
                func.sum(Order.total_amount).label("revenue"),
            )
            .join(
                Order,
                Customer.id == Order.customer_id,
            )
            .group_by(
                Customer.id,
            )
            .order_by(
                func.sum(Order.total_amount).desc()
            )
            .all()
        )

    def revenue_by_employee(self):

        return (
            self.session.query(
                Employee.employee_code,
                Employee.first_name,
                Employee.last_name,
                func.count(Order.id).label("orders"),
                func.sum(Order.total_amount).label("revenue"),
            )
            .join(
                Order,
                Employee.id == Order.employee_id,
            )
            .group_by(
                Employee.id,
            )
            .order_by(
                func.sum(Order.total_amount).desc()
            )
            .all()
        )

    # =====================================================
    # Monthly Revenue
    # =====================================================

    def monthly_revenue(self):

        return (

            self.session.query(

                func.strftime(
                    "%Y-%m",
                    Order.order_date,
                ).label("month"),

                func.sum(
                    Order.total_amount
                ).label("revenue"),

            )

            .group_by("month")

            .order_by("month")

            .all()

        )

    # =====================================================
    # Daily Revenue
    # =====================================================

    def daily_revenue(self):

        return (

            self.session.query(

                func.date(
                    Order.order_date
                ),

                func.sum(
                    Order.total_amount
                ),

            )

            .group_by(
                func.date(
                    Order.order_date
                )
            )

            .all()

        )

    # =====================================================
    # Yearly Revenue
    # =====================================================

    def yearly_revenue(self):

        return (

            self.session.query(

                func.strftime(
                    "%Y",
                    Order.order_date,
                ),

                func.sum(
                    Order.total_amount
                ),

            )

            .group_by(
                func.strftime(
                    "%Y",
                    Order.order_date,
                )
            )

            .all()

        )

    # =====================================================
    # Largest Orders
    # =====================================================

    def largest_orders(
        self,
        limit: int = 10,
    ):

        return (

            self.session.query(Order)

            .order_by(
                Order.total_amount.desc()
            )

            .limit(limit)

            .all()

        )

    # =====================================================
    # Smallest Orders
    # =====================================================

    def smallest_orders(
        self,
        limit: int = 10,
    ):

        return (

            self.session.query(Order)

            .order_by(
                Order.total_amount
            )

            .limit(limit)

            .all()

        )

    # =====================================================
    # Top Customers
    # =====================================================

    def top_customers(
        self,
        limit: int = 10,
    ):

        return (

            self.session.query(

                Customer,

                func.sum(
                    Order.total_amount
                ).label(
                    "revenue"
                ),

            )

            .join(Order)

            .group_by(Customer.id)

            .order_by(
                func.sum(
                    Order.total_amount
                ).desc()
            )

            .limit(limit)

            .all()

        )

    # =====================================================
    # Top Employees
    # =====================================================

    def top_employees(
        self,
        limit: int = 10,
    ):

        return (

            self.session.query(

                Employee,

                func.sum(
                    Order.total_amount
                ).label(
                    "sales"
                ),

            )

            .join(Order)

            .group_by(Employee.id)

            .order_by(
                func.sum(
                    Order.total_amount
                ).desc()
            )

            .limit(limit)

            .all()

        )

    # =====================================================
    # Order Status Summary
    # =====================================================

    def order_status_summary(self):

        return (

            self.session.query(

                Order.order_status,

                func.count(
                    Order.id
                ),

            )

            .group_by(
                Order.order_status
            )

            .all()

        )

    # =====================================================
    # Executive Dashboard
    # =====================================================

    def dashboard_summary(self):

        return {

            "orders":
                self.total_orders(),

            "revenue":
                self.total_revenue(),

            "average_order":
                self.average_order_value(),

            "largest_order":
                self.maximum_order_value(),

            "smallest_order":
                self.minimum_order_value(),

            "completed":
                len(
                    self.completed_orders()
                ),

            "pending":
                len(
                    self.pending_orders()
                ),

            "cancelled":
                len(
                    self.cancelled_orders()
                ),

        }