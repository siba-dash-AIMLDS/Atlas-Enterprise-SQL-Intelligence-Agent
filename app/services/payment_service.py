"""
=========================================================
Enterprise AI Framework

Payment Service

Business Logic Layer

Author : Siba Prasad Dash
Project : Atlas Enterprise SQL Intelligence Agent
=========================================================
"""

from __future__ import annotations

from app.models.payment import Payment

from app.schemas.payment_schema import (
    PaymentCreate,
    PaymentUpdate,
    PaymentResponse,
)

from app.services.base_service import BaseService


class PaymentService(BaseService):
    """
    Enterprise Payment Service
    """

    # =====================================================
    # Validation Helpers
    # =====================================================

    def require_payment(
        self,
        payment_id: int,
    ) -> Payment:

        payment = (
            self.payment_repo
            .get_by_payment_id(
                payment_id
            )
        )

        if payment is None:

            raise ValueError(
                f"Payment {payment_id} not found."
            )

        return payment

    def validate_order(
        self,
        order_id: int,
    ):

        return self.require_order(
            order_id
        )

    # =====================================================
    # Create Payment
    # =====================================================

    def create_payment(
        self,
        payment_data: PaymentCreate,
    ) -> PaymentResponse:

        self.logger.info(
            "Creating Payment %s",
            payment_data.payment_reference,
        )

        if self.payment_repo.payment_exists(
            payment_data.payment_reference
        ):

            raise ValueError(
                "Payment reference already exists."
            )

        order = self.validate_order(
            payment_data.order_id
        )

        payment = Payment(

            order_id=order.id,

            payment_reference=
                payment_data.payment_reference,

            payment_method=
                payment_data.payment_method,

            payment_status=
                payment_data.payment_status,

            amount=
                payment_data.amount,

            payment_date=
                payment_data.payment_date,

        )

        self.payment_repo.add(
            payment
        )

        self.commit()

        self.logger.info(
            "Payment created successfully."
        )

        return PaymentResponse.model_validate(
            payment
        )
        # =====================================================
    # Get Payment
    # =====================================================

    def get_payment(
        self,
        payment_id: int,
    ) -> PaymentResponse:

        payment = self.require_payment(
            payment_id
        )

        return PaymentResponse.model_validate(
            payment
        )

    # =====================================================
    # Get Payment By Order
    # =====================================================

    def get_payment_by_order(
        self,
        order_id: int,
    ) -> PaymentResponse:

        self.validate_order(
            order_id
        )

        payment = (
            self.payment_repo
            .get_by_order(
                order_id
            )
        )

        if payment is None:

            raise ValueError(
                f"Payment not found for Order {order_id}"
            )

        return PaymentResponse.model_validate(
            payment
        )

    # =====================================================
    # Get All Payments
    # =====================================================

    def get_all_payments(
        self,
    ) -> list[PaymentResponse]:

        payments = (
            self.payment_repo
            .get_all_payments()
        )

        return [

            PaymentResponse.model_validate(
                payment
            )

            for payment in payments

        ]

    # =====================================================
    # Payments By Status
    # =====================================================

    def get_payments_by_status(
        self,
        payment_status,
    ) -> list[PaymentResponse]:

        payments = (
            self.payment_repo
            .get_by_status(
                payment_status
            )
        )

        return [

            PaymentResponse.model_validate(
                payment
            )

            for payment in payments

        ]

    # =====================================================
    # Payments By Method
    # =====================================================

    def get_payments_by_method(
        self,
        payment_method,
    ) -> list[PaymentResponse]:

        payments = (
            self.payment_repo
            .get_by_method(
                payment_method
            )
        )

        return [

            PaymentResponse.model_validate(
                payment
            )

            for payment in payments

        ]

    # =====================================================
    # Update Payment
    # =====================================================

    def update_payment(
        self,
        payment_id: int,
        payment_data: PaymentUpdate,
    ) -> PaymentResponse:

        payment = self.require_payment(
            payment_id
        )

        update_data = payment_data.model_dump(
            exclude_unset=True
        )

        for field, value in update_data.items():

            setattr(
                payment,
                field,
                value,
            )

        self.payment_repo.update(
            payment
        )

        self.commit()

        self.logger.info(
            "Payment updated successfully ID=%s",
            payment.id,
        )

        return PaymentResponse.model_validate(
            payment
        )

    # =====================================================
    # Delete Payment
    # =====================================================

    def delete_payment(
        self,
        payment_id: int,
    ) -> bool:

        payment = self.require_payment(
            payment_id
        )

        self.payment_repo.delete(
            payment
        )

        self.commit()

        self.logger.info(
            "Payment deleted successfully ID=%s",
            payment.id,
        )

        return True
        # =====================================================
    # Dashboard Summary
    # =====================================================

    def dashboard_summary(
        self,
    ) -> dict:
        """
        Payment Dashboard.
        """

        return (
            self.payment_repo
            .dashboard_summary()
        )

    # =====================================================
    # Payment Statistics
    # =====================================================

    def payment_statistics(
        self,
    ) -> dict:
        """
        Payment Statistics.
        """

        return (
            self.payment_repo
            .payment_statistics()
        )

    # =====================================================
    # Payments By Month
    # =====================================================

    def payments_by_month(
        self,
    ) -> list[dict]:

        return (
            self.payment_repo
            .payments_by_month()
        )

    # =====================================================
    # Payments By Method
    # =====================================================

    def payments_by_method(
        self,
    ) -> list[dict]:

        return (
            self.payment_repo
            .payments_by_method()
        )

    # =====================================================
    # Payments By Status
    # =====================================================

    def payments_by_status(
        self,
    ) -> list[dict]:

        return (
            self.payment_repo
            .payments_by_status()
        )

    # =====================================================
    # Analytics Summary
    # =====================================================

    def analytics_summary(
        self,
    ) -> dict:
        """
        Payment Analytics.
        """

        return {

            "payments_by_month":
                self.payments_by_month(),

            "payments_by_method":
                self.payments_by_method(),

            "payments_by_status":
                self.payments_by_status(),

        }
        # =====================================================
    # Total Payments
    # =====================================================

    def total_payments(
        self,
    ) -> int:

        return (
            self.payment_repo
            .total_payments()
        )

    # =====================================================
    # Successful Payments
    # =====================================================

    def successful_payments(
        self,
    ) -> int:

        return (
            self.payment_repo
            .successful_payments()
        )

    # =====================================================
    # Pending Payments
    # =====================================================

    def pending_payments(
        self,
    ) -> int:

        return (
            self.payment_repo
            .pending_payments()
        )

    # =====================================================
    # Failed Payments
    # =====================================================

    def failed_payments(
        self,
    ) -> int:

        return (
            self.payment_repo
            .failed_payments()
        )

    # =====================================================
    # Total Revenue
    # =====================================================

    def total_revenue(
        self,
    ) -> float:

        return (
            self.payment_repo
            .total_revenue()
        )

    # =====================================================
    # Total Refunds
    # =====================================================

    def total_refunds(
        self,
    ) -> float:

        return (
            self.payment_repo
            .total_refunds()
        )

    # =====================================================
    # Statistics Summary
    # =====================================================

    def statistics(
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
    # Refund Payment
    # =====================================================

    def refund_payment(
        self,
        payment_id: int,
    ) -> PaymentResponse:

        payment = self.require_payment(
            payment_id
        )

        payment.payment_status = "Refunded"

        self.payment_repo.update(
            payment
        )

        self.commit()

        self.logger.info(
            "Payment %s refunded.",
            payment.payment_reference,
        )

        return PaymentResponse.model_validate(
            payment
        )

    # =====================================================
    # Audit Payment
    # =====================================================

    def audit_payment(
        self,
        payment_id: int,
    ):

        payment = self.require_payment(
            payment_id
        )

        self.logger.info(

            "Payment Audit | "
            "ID=%s "
            "Reference=%s "
            "Order=%s "
            "Status=%s "
            "Method=%s "
            "Amount=%s",

            payment.id,

            payment.payment_reference,

            payment.order_id,

            payment.payment_status,

            payment.payment_method,

            payment.amount,

        )