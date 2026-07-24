"""
=========================================================
Enterprise AI Framework

Payment Repository

Business operations for Payment entity.

Author : Siba Prasad Dash
Project : Atlas Enterprise SQL Intelligence Agent
=========================================================
"""

from __future__ import annotations

from typing import Optional

from sqlalchemy import desc
from sqlalchemy import func

from app.models.payment import Payment

from app.repositories.base_repository import BaseRepository


class PaymentRepository(
    BaseRepository[Payment]
):
    """
    Payment Repository
    """

    # =====================================================
    # Get Payment By ID
    # =====================================================

    def get_by_payment_id(
        self,
        payment_id: int,
    ) -> Optional[Payment]:

        return self.get_by_id(
            Payment,
            payment_id,
        )

    # =====================================================
    # Get Payment By Reference
    # =====================================================

    def get_by_reference(
        self,
        payment_reference: str,
    ) -> Optional[Payment]:

        return (

            self.session.query(
                Payment
            )

            .filter(
                Payment.payment_reference
                == payment_reference
            )

            .first()

        )

    # =====================================================
    # Get Payment By Order
    # =====================================================

    def get_by_order(
        self,
        order_id: int,
    ) -> Optional[Payment]:

        return (

            self.session.query(
                Payment
            )

            .filter(
                Payment.order_id
                == order_id
            )

            .first()

        )

    # =====================================================
    # Get All Payments
    # =====================================================

    def get_all_payments(
        self,
    ):

        return (

            self.session.query(
                Payment
            )

            .order_by(
                desc(
                    Payment.payment_date
                )
            )

            .all()

        )

    # =====================================================
    # Payments By Status
    # =====================================================

    def get_by_status(
        self,
        payment_status,
    ):

        return (

            self.session.query(
                Payment
            )

            .filter(
                Payment.payment_status
                == payment_status
            )

            .order_by(
                desc(
                    Payment.payment_date
                )
            )

            .all()

        )

    # =====================================================
    # Payments By Method
    # =====================================================

    def get_by_method(
        self,
        payment_method,
    ):

        return (

            self.session.query(
                Payment
            )

            .filter(
                Payment.payment_method
                == payment_method
            )

            .order_by(
                desc(
                    Payment.payment_date
                )
            )

            .all()

        )
        # =====================================================
    # Payment Exists
    # =====================================================

    def payment_exists(
        self,
        payment_reference: str,
    ) -> bool:

        return (

            self.get_by_reference(
                payment_reference
            )

            is not None

        )

    # =====================================================
    # Total Payments
    # =====================================================

    def total_payments(
        self,
    ) -> int:

        return (

            self.session.query(

                func.count(
                    Payment.id
                )

            )

            .scalar()

        )

    # =====================================================
    # Successful Payments
    # =====================================================

    def successful_payments(
        self,
    ) -> int:

        return (

            self.session.query(

                func.count(
                    Payment.id
                )

            )

            .filter(

                Payment.payment_status
                == "Completed"

            )

            .scalar()

        )

    # =====================================================
    # Pending Payments
    # =====================================================

    def pending_payments(
        self,
    ) -> int:

        return (

            self.session.query(

                func.count(
                    Payment.id
                )

            )

            .filter(

                Payment.payment_status
                == "Pending"

            )

            .scalar()

        )

    # =====================================================
    # Failed Payments
    # =====================================================

    def failed_payments(
        self,
    ) -> int:

        return (

            self.session.query(

                func.count(
                    Payment.id
                )

            )

            .filter(

                Payment.payment_status
                == "Failed"

            )

            .scalar()

        )

    # =====================================================
    # Total Revenue
    # =====================================================

    def total_revenue(
        self,
    ) -> float:

        value = (

            self.session.query(

                func.sum(
                    Payment.amount
                )

            )

            .scalar()

        )

        return float(
            value or 0
        )

    # =====================================================
    # Total Refunds
    # =====================================================

    def total_refunds(
        self,
    ) -> float:

        value = (

            self.session.query(

                func.sum(
                    Payment.amount
                )

            )

            .filter(

                Payment.payment_status
                == "Refunded"

            )

            .scalar()

        )

        return float(
            value or 0
        )
        # =====================================================
    # Payments By Month
    # =====================================================

    def payments_by_month(
        self,
    ):

        rows = (

            self.session.query(

                func.strftime(

                    "%Y-%m",

                    Payment.payment_date,

                ).label("month"),

                func.sum(
                    Payment.amount
                ).label("amount"),

            )

            .group_by("month")

            .order_by("month")

            .all()

        )

        return [

            {

                "month":
                    row.month,

                "amount":
                    float(row.amount or 0),

            }

            for row in rows

        ]

    # =====================================================
    # Payments By Method
    # =====================================================

    def payments_by_method(
        self,
    ):

        rows = (

            self.session.query(

                Payment.payment_method,

                func.count(
                    Payment.id
                ).label("count"),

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

                "count":
                    row.count,

            }

            for row in rows

        ]

    # =====================================================
    # Payments By Status
    # =====================================================

    def payments_by_status(
        self,
    ):

        rows = (

            self.session.query(

                Payment.payment_status,

                func.count(
                    Payment.id
                ).label("count"),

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

                "count":
                    row.count,

            }

            for row in rows

        ]

    # =====================================================
    # Dashboard Summary
    # =====================================================

    def dashboard_summary(
        self,
    ) -> dict:

        return {

            "total_payments":
                self.total_payments(),

            "successful_payments":
                self.successful_payments(),

            "pending_payments":
                self.pending_payments(),

            "failed_payments":
                self.failed_payments(),

            "total_revenue":
                self.total_revenue(),

            "total_refunds":
                self.total_refunds(),

        }

    # =====================================================
    # Payment Statistics
    # =====================================================

    def payment_statistics(
        self,
    ) -> dict:

        return {

            "total_payments":
                self.total_payments(),

            "successful_payments":
                self.successful_payments(),

            "pending_payments":
                self.pending_payments(),

            "failed_payments":
                self.failed_payments(),

            "total_revenue":
                self.total_revenue(),

            "total_refunds":
                self.total_refunds(),

        }

    # =====================================================
    # Repository Health
    # =====================================================

    def repository_health(
        self,
    ) -> dict:

        return {

            "repository":
                "PaymentRepository",

            "status":
                "Healthy",

            "records":
                self.total_payments(),

        }