"""
=========================================================
Enterprise AI Framework

Analytics Schema

Business Intelligence DTOs

Author : Siba Prasad Dash
Version : 1.0
=========================================================
"""

from __future__ import annotations

from decimal import Decimal

from .base_schema import BaseSchema


# =========================================================
# Sales Summary
# =========================================================

class SalesSummary(BaseSchema):
    """
    Overall Sales KPIs
    """

    total_sales: Decimal

    total_orders: int

    average_order_value: Decimal


# =========================================================
# Customer Analytics
# =========================================================

class TopCustomer(BaseSchema):
    """
    Top Customer
    """

    customer_code: str

    customer_name: str

    total_orders: int

    revenue: Decimal


# =========================================================
# Product Analytics
# =========================================================

class TopProduct(BaseSchema):
    """
    Top Selling Product
    """

    product_code: str

    product_name: str

    quantity_sold: int

    revenue: Decimal


# =========================================================
# Employee Analytics
# =========================================================

class TopEmployee(BaseSchema):
    """
    Employee Performance
    """

    employee_code: str

    employee_name: str

    orders_processed: int

    revenue: Decimal


# =========================================================
# Region Analytics
# =========================================================

class RegionSales(BaseSchema):
    """
    Region-wise Sales
    """

    region_name: str

    total_sales: Decimal

    total_orders: int


# =========================================================
# Category Analytics
# =========================================================

class CategorySales(BaseSchema):
    """
    Category-wise Sales
    """

    category_name: str

    revenue: Decimal

    products_sold: int


# =========================================================
# Supplier Analytics
# =========================================================

class SupplierSales(BaseSchema):
    """
    Supplier Performance
    """

    supplier_name: str

    revenue: Decimal

    products_supplied: int


# =========================================================
# Inventory Analytics
# =========================================================

class InventorySummary(BaseSchema):
    """
    Inventory Summary
    """

    inventory_value: Decimal

    total_products: int

    low_stock_products: int

    out_of_stock_products: int


class LowStockProduct(BaseSchema):
    """
    Low Stock Product
    """

    product_code: str

    product_name: str

    quantity: int

    reorder_level: int


# =========================================================
# Payment Analytics
# =========================================================

class PaymentSummary(BaseSchema):
    """
    Payment Summary
    """

    total_collection: Decimal

    completed_payments: int

    pending_payments: int

    failed_payments: int

    success_rate: float


class PaymentMethodSummary(BaseSchema):
    """
    Payment Method Summary
    """

    payment_method: str

    transactions: int

    amount: Decimal