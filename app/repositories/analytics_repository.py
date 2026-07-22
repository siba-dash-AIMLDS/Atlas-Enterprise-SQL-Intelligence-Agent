"""
=============================================================
Enterprise AI Framework
Analytics Repository
=============================================================

Enterprise Analytics Repository

Provides reusable business intelligence queries across
multiple entities.

Author  : Siba Prasad Dash
Version : 1.0
=============================================================
"""

from __future__ import annotations

from sqlalchemy import func

from app.models.category import Category
from app.models.customer import Customer
from app.models.employee import Employee
from app.models.inventory import Inventory
from app.models.order import Order
from app.models.order_item import OrderItem
from app.models.payment import Payment
from app.models.product import Product
from app.models.region import Region
from app.models.supplier import Supplier


class AnalyticsRepository:

    def __init__(self, session):

        self.session = session

    # =====================================================
    # SALES ANALYTICS
    # =====================================================

    def total_sales(self):

        return (
            self.session.query(
                func.sum(Order.total_amount)
            ).scalar()
            or 0
        )

    def total_orders(self):

        return (
            self.session.query(
                func.count(Order.id)
            ).scalar()
        )

    def average_order_value(self):

        return (
            self.session.query(
                func.avg(Order.total_amount)
            ).scalar()
            or 0
        )

    # =====================================================
    # TOP PRODUCTS
    # =====================================================

    def top_products(self, limit=10):

        return (

            self.session.query(

                Product.product_name,

                func.sum(
                    OrderItem.quantity
                ).label("quantity"),

                func.sum(
                    OrderItem.line_total
                ).label("sales"),

            )

            .join(
                OrderItem,
                Product.id ==
                OrderItem.product_id,
            )

            .group_by(Product.id)

            .order_by(
                func.sum(
                    OrderItem.line_total
                ).desc()
            )

            .limit(limit)

            .all()

        )

    # =====================================================
    # TOP CUSTOMERS
    # =====================================================

    def top_customers(self, limit=10):

        return (

            self.session.query(

                Customer.customer_code,

                Customer.first_name,

                Customer.last_name,

                func.sum(
                    Order.total_amount
                ).label("sales"),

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
    # TOP EMPLOYEES
    # =====================================================

    def top_employees(self, limit=10):

        return (

            self.session.query(

                Employee.employee_code,

                Employee.first_name,

                Employee.last_name,

                func.sum(
                    Order.total_amount
                ).label("sales"),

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
    # SALES BY REGION
    # =====================================================

    def sales_by_region(self):

        return (

            self.session.query(

                Region.region_name,

                func.sum(
                    Order.total_amount
                ),

            )

            .join(
                Customer,
                Region.id ==
                Customer.region_id,
            )

            .join(
                Order,
                Customer.id ==
                Order.customer_id,
            )

            .group_by(
                Region.region_name
            )

            .all()

        )

    # =====================================================
    # SALES BY CATEGORY
    # =====================================================

    def sales_by_category(self):

        return (

            self.session.query(

                Category.category_name,

                func.sum(
                    OrderItem.line_total
                ),

            )

            .join(Product)

            .join(OrderItem)

            .group_by(
                Category.category_name
            )

            .all()

        )

    # =====================================================
    # SALES BY SUPPLIER
    # =====================================================

    def sales_by_supplier(self):

        return (

            self.session.query(

                Supplier.supplier_name,

                func.sum(
                    OrderItem.line_total
                ),

            )

            .join(Product)

            .join(OrderItem)

            .group_by(
                Supplier.supplier_name
            )

            .all()

        )

    # =====================================================
    # INVENTORY
    # =====================================================

    def inventory_value(self):

        rows = (

            self.session.query(

                Product.unit_price,

                Inventory.quantity_in_stock,

            )

            .join(
                Inventory,
                Product.id ==
                Inventory.product_id,
            )

            .all()

        )

        total = 0

        for price, qty in rows:

            total += price * qty

        return total

    def low_stock_products(self):

        return (

            self.session.query(

                Product.product_name,

                Inventory.quantity_in_stock,

                Inventory.reorder_level,

            )

            .join(Inventory)

            .filter(

                Inventory.quantity_in_stock <=
                Inventory.reorder_level

            )

            .all()

        )

    def out_of_stock_products(self):

        return (

            self.session.query(

                Product.product_name,

            )

            .join(Inventory)

            .filter(
                Inventory.quantity_in_stock == 0
            )

            .all()

        )

    # =====================================================
    # PAYMENTS
    # =====================================================

    def payment_summary(self):

        return (

            self.session.query(

                Payment.payment_status,

                func.count(Payment.id),

                func.sum(Payment.amount),

            )

            .group_by(
                Payment.payment_status
            )

            .all()

        )

    def payment_method_summary(self):

        return (

            self.session.query(

                Payment.payment_method,

                func.count(Payment.id),

            )

            .group_by(
                Payment.payment_method
            )

            .all()

        )

    # =====================================================
    # EXECUTIVE DASHBOARD
    # =====================================================

    def executive_dashboard(self):

        return {

            "total_sales":
                self.total_sales(),

            "total_orders":
                self.total_orders(),

            "average_order":
                self.average_order_value(),

            "inventory_value":
                self.inventory_value(),

            "top_customers":
                self.top_customers(5),

            "top_products":
                self.top_products(5),

            "top_employees":
                self.top_employees(5),

            "sales_by_region":
                self.sales_by_region(),

            "payment_summary":
                self.payment_summary(),

            "low_stock":
                self.low_stock_products(),

        }