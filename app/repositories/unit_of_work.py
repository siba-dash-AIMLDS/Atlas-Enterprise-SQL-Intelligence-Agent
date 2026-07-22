"""
=========================================================
Enterprise AI Framework

Unit Of Work

Author : Siba Prasad Dash
Project : Atlas Enterprise SQL Intelligence Agent

Description
-----------
Coordinates all repositories within a single database
transaction.

Responsibilities
----------------
• Repository Management
• Transaction Management
• Commit
• Rollback
• Context Manager Support
=========================================================
"""

from __future__ import annotations

from sqlalchemy.orm import Session

from app.repositories.analytics_repository import AnalyticsRepository
from app.repositories.customer_repository import CustomerRepository
from app.repositories.employee_repository import EmployeeRepository
from app.repositories.inventory_repository import InventoryRepository
from app.repositories.order_repository import OrderRepository
from app.repositories.payment_repository import PaymentRepository
from app.repositories.product_repository import ProductRepository


class UnitOfWork:
    """
    Enterprise Unit Of Work

    Owns all repositories that participate in a
    single database transaction.
    """

    def __init__(
        self,
        session: Session,
    ) -> None:

        self.session = session

        # -----------------------------
        # Repository Instances
        # -----------------------------

        self.customer = CustomerRepository(session)

        self.employee = EmployeeRepository(session)

        self.product = ProductRepository(session)

        self.inventory = InventoryRepository(session)

        self.order = OrderRepository(session)

        self.payment = PaymentRepository(session)

        self.analytics = AnalyticsRepository(session)

    # --------------------------------------------------

    def commit(self) -> None:
        """
        Commit transaction.
        """

        self.session.commit()

    # --------------------------------------------------

    def rollback(self) -> None:
        """
        Rollback transaction.
        """

        self.session.rollback()

    # --------------------------------------------------

    def close(self) -> None:
        """
        Close database session.
        """

        self.session.close()

    # --------------------------------------------------

    def __enter__(self):

        return self

    # --------------------------------------------------

    def __exit__(
        self,
        exc_type,
        exc_value,
        traceback,
    ):

        if exc_type:

            self.rollback()

        else:

            self.commit()

        self.close()

        return False