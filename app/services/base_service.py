"""
=========================================================
Enterprise AI Framework

Base Service

Author : Siba Prasad Dash
Project : Atlas Enterprise SQL Intelligence Agent

Description
-----------
Provides common functionality shared by every business
service.

All business services inherit from this class.

Responsibilities
----------------
• Unit Of Work
• Transaction Management
• Logging
• Repository Access
• Validation
• Exception Handling
=========================================================
"""

from __future__ import annotations

from typing import Any
from typing import Callable
from typing import Optional

from sqlalchemy.orm import Session

from app.exceptions import DatabaseException
from app.logging import get_logger
from app.repositories.analytics_repository import AnalyticsRepository
from app.repositories.customer_repository import CustomerRepository
from app.repositories.employee_repository import EmployeeRepository
from app.repositories.inventory_repository import InventoryRepository
from app.repositories.order_repository import OrderRepository
from app.repositories.payment_repository import PaymentRepository
from app.repositories.product_repository import ProductRepository
from app.repositories.unit_of_work import UnitOfWork


class BaseService:
    """
    Base class for all business services.
    """

    def __init__(
        self,
        session: Session,
    ) -> None:

        self.session = session

        self.uow = UnitOfWork(session)

        self.logger = get_logger(
            self.__class__.__name__
        )

    # =====================================================
    # Repository Properties
    # =====================================================

    @property
    def customer_repo(self) -> CustomerRepository:
        return self.uow.customer

    @property
    def employee_repo(self) -> EmployeeRepository:
        return self.uow.employee

    @property
    def product_repo(self) -> ProductRepository:
        return self.uow.product

    @property
    def inventory_repo(self) -> InventoryRepository:
        return self.uow.inventory

    @property
    def order_repo(self) -> OrderRepository:
        return self.uow.order

    @property
    def payment_repo(self) -> PaymentRepository:
        return self.uow.payment

    @property
    def analytics_repo(self) -> AnalyticsRepository:
        return self.uow.analytics

    # =====================================================
    # Transaction Helpers
    # =====================================================

    def commit(self) -> None:
        """
        Commit current transaction.
        """

        try:

            self.uow.commit()

            self.logger.info(
                "Transaction committed."
            )

        except Exception as ex:

            self.uow.rollback()

            self.logger.exception(
                "Commit failed."
            )

            raise DatabaseException(
                str(ex)
            ) from ex

    def rollback(self) -> None:
        """
        Rollback current transaction.
        """

        self.uow.rollback()

        self.logger.warning(
            "Transaction rolled back."
        )

    # =====================================================
    # Generic Execution Wrapper
    # =====================================================

    def execute(
        self,
        operation: Callable[..., Any],
        *args,
        **kwargs,
    ) -> Any:
        """
        Execute a business operation safely.
        """

        self.logger.info(
            "Executing %s",
            operation.__name__,
        )

        try:

            result = operation(
                *args,
                **kwargs,
            )

            self.commit()

            return result

        except Exception:

            self.rollback()

            self.logger.exception(
                "%s failed.",
                operation.__name__,
            )

            raise

    # =====================================================
    # Logging Helpers
    # =====================================================

    def debug(
        self,
        message: str,
        *args,
    ) -> None:

        self.logger.debug(
            message,
            *args,
        )

    def info(
        self,
        message: str,
        *args,
    ) -> None:

        self.logger.info(
            message,
            *args,
        )

    def warning(
        self,
        message: str,
        *args,
    ) -> None:

        self.logger.warning(
            message,
            *args,
        )

    def error(
        self,
        message: str,
        *args,
    ) -> None:

        self.logger.error(
            message,
            *args,
        )
    # =====================================================
    # Require Customer
    # =====================================================

    def require_customer(
        self,
        customer_id: int,
    ):

        customer = self.customer_repo.get_by_customer_id(
            customer_id
        )

        if customer is None:

            raise ValueError(
                f"Customer {customer_id} not found."
            )

        return customer
