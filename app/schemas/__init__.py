"""
=========================================================
Enterprise AI Framework

Schemas Package

Author : Siba Prasad Dash
Version : 1.0
=========================================================
"""

from .base_schema import BaseSchema, TimestampSchema

from .customer_schema import (
    CustomerBase,
    CustomerCreate,
    CustomerUpdate,
    CustomerResponse,
)

from .employee_schema import (
    EmployeeBase,
    EmployeeCreate,
    EmployeeUpdate,
    EmployeeResponse,
)

from .product_schema import (
    ProductBase,
    ProductCreate,
    ProductUpdate,
    ProductResponse,
)

from .inventory_schema import (
    InventoryBase,
    InventoryCreate,
    InventoryUpdate,
    InventoryResponse,
)

from .order_schema import (
    OrderBase,
    OrderCreate,
    OrderUpdate,
    OrderResponse,
)

from .payment_schema import (
    PaymentBase,
    PaymentCreate,
    PaymentUpdate,
    PaymentResponse,
)