"""
=========================================================
Enterprise AI Framework

Dashboard Schema

Executive Dashboard DTOs

Author : Siba Prasad Dash
Version : 1.0
=========================================================
"""

from __future__ import annotations

from .analytics_schema import (
    CategorySales,
    InventorySummary,
    PaymentSummary,
    RegionSales,
    SalesSummary,
    SupplierSales,
    TopCustomer,
    TopEmployee,
    TopProduct,
)

from .base_schema import BaseSchema


# =========================================================
# Executive Dashboard
# =========================================================

class ExecutiveDashboard(BaseSchema):
    """
    Executive Dashboard
    """

    sales: SalesSummary

    inventory: InventorySummary

    payment: PaymentSummary

    top_customers: list[TopCustomer]

    top_products: list[TopProduct]

    top_employees: list[TopEmployee]


# =========================================================
# Sales Dashboard
# =========================================================

class SalesDashboard(BaseSchema):
    """
    Sales Dashboard
    """

    summary: SalesSummary

    top_customers: list[TopCustomer]

    top_products: list[TopProduct]

    regional_sales: list[RegionSales]


# =========================================================
# Inventory Dashboard
# =========================================================

class InventoryDashboard(BaseSchema):
    """
    Inventory Dashboard
    """

    inventory: InventorySummary

    low_stock_products: list
    #low_stock_products: list[LowStockProduct]

# =========================================================
# Finance Dashboard
# =========================================================

class FinanceDashboard(BaseSchema):
    """
    Finance Dashboard
    """

    payment_summary: PaymentSummary

    supplier_sales: list[SupplierSales]


# =========================================================
# Business Dashboard
# =========================================================

class BusinessDashboard(BaseSchema):
    """
    Enterprise Business Dashboard
    """

    executive: ExecutiveDashboard

    sales: SalesDashboard

    inventory: InventoryDashboard

    finance: FinanceDashboard


# =========================================================
# AI Response DTO
# =========================================================

class AIQueryResponse(BaseSchema):
    """
    AI Assistant Response
    """

    question: str

    answer: str

    sql_query: str | None = None

    execution_time: float | None = None

    rows_returned: int | None = None

    confidence: float | None = None