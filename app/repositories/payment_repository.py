"""
=============================================================
Enterprise AI Framework
Payment Repository
=============================================================

Business Repository for Payment Transactions

Supports

✔ Payment Retrieval
✔ Payment Status Analytics
✔ Revenue Analytics
✔ Payment Method Analytics
✔ Executive Dashboard

Author  : Siba Prasad Dash
Version : 1.0
=============================================================
"""

from __future__ import annotations

from datetime import date
from datetime import datetime
from decimal import Decimal
from typing import Optional

from sqlalchemy import and_
from sqlalchemy import func

from app.models.enums import (
    PaymentMethod,
    PaymentStatus,
)
from app.models.payment import Payment
from app.repositories.base_repository import BaseRepository


class PaymentRepository(BaseRepository[Payment]):
    """
    Enterprise Payment Repository
    """

    # =====================================================
    # Basic Retrieval
    # =====================================================

    def get_payment(
        self,
        payment_id: int,
    ) -> Optional[Payment]:

        return self.get_by_id(
            Payment,
            payment_id,
        )

    def get_by_reference(
        self,
        reference: str,
    ) -> Optional[Payment]:

        return (
            self.session.query(Payment)
            .filter(
                Payment.payment_reference == reference
            )
            .first()
        )

    def get_all_payments(self):

        return (
            self.session.query(Payment)
            .order_by(
                Payment.payment_date.desc()
            )
            .all()
        )

    # =====================================================
    # Date Queries
    # =====================================================

    def payments_today(self):

        return (
            self.session.query(Payment)
            .filter(
                func.date(
                    Payment.payment_date
                ) == date.today()
            )
            .all()
        )

    def payments_between_dates(
        self,
        start_date: datetime,
        end_date: datetime,
    ):

        return (
            self.session.query(Payment)
            .filter(
                and_(

                    Payment.payment_date >= start_date,

                    Payment.payment_date <= end_date,

                )
            )
            .all()
        )

    def latest_payments(
        self,
        limit: int = 10,
    ):

        return (
            self.session.query(Payment)
            .order_by(
                Payment.payment_date.desc()
            )
            .limit(limit)
            .all()
        )

    # =====================================================
    # Status Filters
    # =====================================================

    def by_status(
        self,
        status: PaymentStatus,
    ):

        return (
            self.session.query(Payment)
            .filter(
                Payment.payment_status == status
            )
            .all()
        )

    def completed(self):

        return self.by_status(
            PaymentStatus.COMPLETED
        )

    def pending(self):

        return self.by_status(
            PaymentStatus.PENDING
        )

    def failed(self):

        return self.by_status(
            PaymentStatus.FAILED
        )

    # =====================================================
    # Payment Method Filters
    # =====================================================

    def by_method(
        self,
        method: PaymentMethod,
    ):

        return (
            self.session.query(Payment)
            .filter(
                Payment.payment_method == method
            )
            .all()
        )

    def credit_card(self):

        return self.by_method(
            PaymentMethod.CREDIT_CARD
        )

    def debit_card(self):

        return self.by_method(
            PaymentMethod.DEBIT_CARD
        )

    def upi(self):

        return self.by_method(
            PaymentMethod.UPI
        )

    def bank_transfer(self):

        return self.by_method(
            PaymentMethod.BANK_TRANSFER
        )

    def cash(self):

        return self.by_method(
            PaymentMethod.CASH
        )

    # =====================================================
    # Financial Analytics
    # =====================================================

    def total_collection(self):

        total = (
            self.session.query(
                func.sum(Payment.amount)
            )
            .scalar()
        )

        return total or Decimal("0.00")

    def average_payment(self):

        avg = (
            self.session.query(
                func.avg(Payment.amount)
            )
            .scalar()
        )

        return avg or Decimal("0.00")

    def largest_payment(self):

        return (
            self.session.query(
                func.max(Payment.amount)
            )
            .scalar()
        )

    def smallest_payment(self):

        return (
            self.session.query(
                func.min(Payment.amount)
            )
            .scalar()
        )

    # =====================================================
    # Revenue Trends
    # =====================================================

    def daily_collection(self):

        return (

            self.session.query(

                func.date(
                    Payment.payment_date
                ),

                func.sum(
                    Payment.amount
                ),

            )

            .group_by(
                func.date(
                    Payment.payment_date
                )
            )

            .all()

        )

    def monthly_collection(self):

        return (

            self.session.query(

                func.strftime(
                    "%Y-%m",
                    Payment.payment_date,
                ),

                func.sum(
                    Payment.amount
                ),

            )

            .group_by(
                func.strftime(
                    "%Y-%m",
                    Payment.payment_date,
                )
            )

            .all()

        )

    def yearly_collection(self):

        return (

            self.session.query(

                func.strftime(
                    "%Y",
                    Payment.payment_date,
                ),

                func.sum(
                    Payment.amount
                ),

            )

            .group_by(
                func.strftime(
                    "%Y",
                    Payment.payment_date,
                )
            )

            .all()

        )

    # =====================================================
    # Analytics
    # =====================================================

    def payment_status_summary(self):

        return (

            self.session.query(

                Payment.payment_status,

                func.count(
                    Payment.id
                ),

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

                func.count(
                    Payment.id
                ),

            )

            .group_by(
                Payment.payment_method
            )

            .all()

        )

    def success_rate(self):

        total = self.session.query(
            func.count(Payment.id)
        ).scalar()

        success = self.session.query(
            func.count(Payment.id)
        ).filter(
            Payment.payment_status ==
            PaymentStatus.COMPLETED
        ).scalar()

        if total == 0:

            return 0

        return round(
            success * 100 / total,
            2,
        )

    # =====================================================
    # Dashboard
    # =====================================================

    def dashboard_summary(self):

        return {

            "payments":
                self.count(Payment),

            "collection":
                self.total_collection(),

            "average_payment":
                self.average_payment(),

            "largest_payment":
                self.largest_payment(),

            "success_rate":
                self.success_rate(),

            "completed":
                len(
                    self.completed()
                ),

            "pending":
                len(
                    self.pending()
                ),

            "failed":
                len(
                    self.failed()
                ),

        }