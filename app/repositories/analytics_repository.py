"""
=========================================================
Enterprise AI Framework

Analytics Repository

Enterprise Business Intelligence Repository

Author : Siba Prasad Dash
Project : Atlas Enterprise SQL Intelligence Agent
=========================================================
"""

from __future__ import annotations

from sqlalchemy import func

from app.models.customer import Customer
from app.models.employee import Employee
from app.models.order import Order
from app.models.order_item import OrderItem
from app.models.payment import Payment
from app.models.product import Product
from app.models.inventory import Inventory
from app.models.region import Region
from app.models.category import Category
from app.models.supplier import Supplier


class AnalyticsRepository:
    """
    Enterprise Analytics Repository
    """

    def __init__(self, session):

        self.session = session

    # =====================================================
    # Sales Summary
    # =====================================================

    def total_sales(self) -> float:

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
    # Total Orders
    # =====================================================

    def total_orders(self) -> int:

        return (

            self.session.query(

                func.count(
                    Order.id
                )

            )

            .scalar()

        )

    # =====================================================
    # Average Order Value
    # =====================================================

    def average_order_value(self) -> float:

        value = (

            self.session.query(

                func.avg(
                    Order.total_amount
                )

            )

            .scalar()

        )

        return float(
            value or 0
        )

    # =====================================================
    # Total Customers
    # =====================================================

    def total_customers(self) -> int:

        return (

            self.session.query(

                func.count(
                    Customer.id
                )

            )

            .scalar()

        )

    # =====================================================
    # Total Employees
    # =====================================================

    def total_employees(self) -> int:

        return (

            self.session.query(

                func.count(
                    Employee.id
                )

            )

            .scalar()

        )

    # =====================================================
    # Total Products
    # =====================================================

    def total_products(self) -> int:

        return (

            self.session.query(

                func.count(
                    Product.id
                )

            )

            .scalar()

        )

    # =====================================================
    # Total Payments
    # =====================================================

    def total_payments(self) -> int:

        return (

            self.session.query(

                func.count(
                    Payment.id
                )

            )

            .scalar()

        )
    # =====================================================
    # Top Products
    # =====================================================

    def top_products(
        self,
        limit: int = 10,
    ):

        rows = (

            self.session.query(

                Product.product_code,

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

            .group_by(
                Product.id
            )

            .order_by(

                func.sum(
                    OrderItem.line_total
                ).desc()

            )

            .limit(limit)

            .all()

        )

        return [

            {

                "product_code":
                    row.product_code,

                "product_name":
                    row.product_name,

                "quantity_sold":
                    int(row.quantity or 0),

                "revenue":
                    float(row.sales or 0),

            }

            for row in rows

        ]

    # =====================================================
    # Top Customers
    # =====================================================

    def top_customers(
        self,
        limit: int = 10,
    ):

        rows = (

            self.session.query(

                Customer.customer_code,

                Customer.first_name,

                Customer.last_name,

                func.count(
                    Order.id
                ).label("orders"),

                func.sum(
                    Order.total_amount
                ).label("sales"),

            )

            .join(Order)

            .group_by(
                Customer.id
            )

            .order_by(

                func.sum(
                    Order.total_amount
                ).desc()

            )

            .limit(limit)

            .all()

        )

        return [

            {

                "customer_code":
                    row.customer_code,

                "customer_name":
                    f"{row.first_name} {row.last_name}",

                "total_orders":
                    row.orders,

                "revenue":
                    float(row.sales or 0),

            }

            for row in rows

        ]

    # =====================================================
    # Top Employees
    # =====================================================

    def top_employees(
        self,
        limit: int = 10,
    ):

        rows = (

            self.session.query(

                Employee.employee_code,

                Employee.first_name,

                Employee.last_name,

                func.count(
                    Order.id
                ).label("orders"),

                func.sum(
                    Order.total_amount
                ).label("sales"),

            )

            .join(Order)

            .group_by(
                Employee.id
            )

            .order_by(

                func.sum(
                    Order.total_amount
                ).desc()

            )

            .limit(limit)

            .all()

        )

        return [

            {

                "employee_code":
                    row.employee_code,

                "employee_name":
                    f"{row.first_name} {row.last_name}",

                "orders_processed":
                    row.orders,

                "revenue":
                    float(row.sales or 0),

            }

            for row in rows

        ]

    # =====================================================
    # Sales By Region
    # =====================================================

    def sales_by_region(
        self,
    ):

        rows = (

            self.session.query(

                Region.region_name,

                func.count(
                    Order.id
                ).label("orders"),

                func.sum(
                    Order.total_amount
                ).label("sales"),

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

        return [

            {

                "region_name":
                    row.region_name,

                "total_orders":
                    row.orders,

                "total_sales":
                    float(row.sales or 0),

            }

            for row in rows

        ]
    # =====================================================
    # Sales By Category
    # =====================================================

    def sales_by_category(self):

        rows = (

            self.session.query(

                Category.category_name,

                func.sum(OrderItem.line_total).label("sales"),

                func.sum(OrderItem.quantity).label("products"),

            )

            .select_from(Category)

            .join(
                Product,
                Product.category_id == Category.id
            )

            .join(
                OrderItem,
                OrderItem.product_id == Product.id
            )

            .group_by(
                Category.category_name
            )

            .all()

        )

        return [

            {

                "category_name": row.category_name,

                "revenue": float(row.sales or 0),

                "products_sold": int(row.products or 0),

            }

            for row in rows
        ]
    # =====================================================
    # Sales By Supplier
    # =====================================================

    def sales_by_supplier(
        self,
    ):

        rows = (
            self.session.query(
                Supplier.supplier_name,func.sum(OrderItem.line_total).label("sales"),

                func.sum(
                    OrderItem.quantity
                ).label("products"),

                )

            .select_from(Supplier)

            .join(
                Product,
                Product.supplier_id == Supplier.id
            )

            .join(
                OrderItem,
                OrderItem.product_id == Product.id
            )

            .group_by(
                Supplier.supplier_name
            )

            .all()
        )

        return [

            {

                "supplier_name":
                    row.supplier_name,

                "revenue":
                    float(row.sales or 0),

                "products_supplied":
                    int(row.products or 0),

            }

            for row in rows

        ]

    # =====================================================
    # Inventory Value
    # =====================================================

    def inventory_value(
        self,
    ) -> float:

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

            total += float(price) * qty

        return total

    # =====================================================
    # Low Stock Products
    # =====================================================

    def low_stock_products(
        self,
    ):

        rows = (

            self.session.query(

                Product.product_code,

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

        return [

            {

                "product_code":
                    row.product_code,

                "product_name":
                    row.product_name,

                "quantity":
                    row.quantity_in_stock,

                "reorder_level":
                    row.reorder_level,

            }

            for row in rows

        ]

    # =====================================================
    # Out Of Stock Products
    # =====================================================

    def out_of_stock_products(
        self,
    ):

        rows = (

            self.session.query(

                Product.product_code,

                Product.product_name,

            )

            .join(Inventory)

            .filter(
                Inventory.quantity_in_stock == 0
            )

            .all()

        )

        return [

            {

                "product_code":
                    row.product_code,

                "product_name":
                    row.product_name,

            }

            for row in rows

        ]

    # =====================================================
    # Payment Summary
    # =====================================================

    def payment_summary(
        self,
    ):

        rows = (

            self.session.query(

                Payment.payment_status,

                func.count(
                    Payment.id
                ).label("transactions"),

                func.sum(
                    Payment.amount
                ).label("amount"),

            )

            .group_by(
                Payment.payment_status
            )

            .all()

        )

        return [

            {

                "payment_status":
                    str(row.payment_status),

                "transactions":
                    row.transactions,

                "amount":
                    float(row.amount or 0),

            }

            for row in rows

        ]

    # =====================================================
    # Payment Method Summary
    # =====================================================

    def payment_method_summary(
        self,
    ):

        rows = (

            self.session.query(

                Payment.payment_method,

                func.count(
                    Payment.id
                ).label("transactions"),

                func.sum(
                    Payment.amount
                ).label("amount"),

            )

            .group_by(
                Payment.payment_method
            )

            .all()

        )

        return [

            {

                "payment_method":
                    str(row.payment_method),

                "transactions":
                    row.transactions,

                "amount":
                    float(row.amount or 0),

            }

            for row in rows

        ]
    # =====================================================
    # Sales Summary
    # =====================================================

    def sales_summary(
        self,
    ) -> dict:

        return {

            "total_sales":
                self.total_sales(),

            "total_orders":
                self.total_orders(),

            "average_order_value":
                self.average_order_value(),

        }

    # =====================================================
    # Enterprise KPIs
    # =====================================================

    def enterprise_kpis(
        self,
    ) -> dict:

        return {

            "customers":
                self.total_customers(),

            "employees":
                self.total_employees(),

            "products":
                self.total_products(),

            "orders":
                self.total_orders(),

            "payments":
                self.total_payments(),

            "sales":
                self.total_sales(),

            "inventory_value":
                self.inventory_value(),

        }

    # =====================================================
    # Executive Dashboard
    # =====================================================

    def executive_dashboard(
        self,
    ) -> dict:

        return {

            "sales_summary":
                self.sales_summary(),

            "enterprise_kpis":
                self.enterprise_kpis(),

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

            "low_stock_products":
                self.low_stock_products(),

        }

    # =====================================================
    # Complete Dashboard
    # =====================================================

    def complete_dashboard(
        self,
    ) -> dict:

        return {

            "executive":
                self.executive_dashboard(),

            "customers":
                self.top_customers(),

            "products":
                self.top_products(),

            "employees":
                self.top_employees(),

            "regions":
                self.sales_by_region(),

            "categories":
                self.sales_by_category(),

            "suppliers":
                self.sales_by_supplier(),

            "payments":
                self.payment_summary(),

            "payment_methods":
                self.payment_method_summary(),

            "inventory":

                {

                    "inventory_value":
                        self.inventory_value(),

                    "low_stock":
                        self.low_stock_products(),

                    "out_of_stock":
                        self.out_of_stock_products(),

                },

        }

    # =====================================================
    # Repository Health
    # =====================================================

    def repository_health(
        self,
    ) -> dict:

        return {

            "repository":
                "AnalyticsRepository",

            "status":
                "Healthy",

            "version":
                "1.0",

            "entities":

                [

                    "Customer",

                    "Employee",

                    "Product",

                    "Inventory",

                    "Order",

                    "Payment",

                ],

        }