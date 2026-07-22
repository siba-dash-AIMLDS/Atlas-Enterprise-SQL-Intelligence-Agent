"""
=============================================================
Enterprise AI Framework
Repository Package
=============================================================

Reusable Repository Framework

This package provides reusable repository implementations
for all Enterprise AI applications.

Author  : Siba Prasad Dash
Project : Enterprise AI Framework
Version : 1.0

BaseRepository – Generic CRUD foundation.
UnitOfWork – Transaction coordination.
CustomerRepository – Customer operations and analytics.
EmployeeRepository – Employee management and reporting.
ProductRepository – Product and inventory queries.
OrderRepository – Sales, revenue, KPIs, and order analytics.
PaymentRepository – Financial analytics and payment intelligence.
AnalyticsRepository – Cross-domain business intelligence.
=============================================================
"""

from app.repositories.base_repository import BaseRepository

__all__ = [
    "BaseRepository",
]