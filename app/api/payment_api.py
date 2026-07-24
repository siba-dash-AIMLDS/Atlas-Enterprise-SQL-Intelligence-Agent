"""
=========================================================
Enterprise AI Framework

Payment REST API

Author : Siba Prasad Dash
Project : Atlas Enterprise SQL Intelligence Agent
=========================================================
"""

from __future__ import annotations

from typing import List

from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from sqlalchemy.orm import Session

from app.api.dependencies import get_db

from app.schemas.payment_schema import (
    PaymentCreate,
    PaymentUpdate,
    PaymentResponse,
)

from app.services.payment_service import PaymentService


router = APIRouter(

    prefix="/payments",

    tags=["Payments"],

)

# =====================================================
# Dashboard
# =====================================================

@router.get("/dashboard")
def dashboard(
    db: Session = Depends(get_db),
):

    service = PaymentService(db)

    return service.dashboard_summary()


# =====================================================
# Statistics
# =====================================================

@router.get("/statistics")
def statistics(
    db: Session = Depends(get_db),
):

    service = PaymentService(db)

    return service.statistics()


# =====================================================
# Analytics
# =====================================================

@router.get("/analytics")
def analytics(
    db: Session = Depends(get_db),
):

    service = PaymentService(db)

    return service.analytics_summary()


# =====================================================
# Payments By Status
# =====================================================

@router.get("/status/{payment_status}")
def payments_by_status(
    payment_status: str,
    db: Session = Depends(get_db),
):

    service = PaymentService(db)

    return service.get_payments_by_status(
        payment_status
    )


# =====================================================
# Payments By Method
# =====================================================

@router.get("/method/{payment_method}")
def payments_by_method(
    payment_method: str,
    db: Session = Depends(get_db),
):

    service = PaymentService(db)

    return service.get_payments_by_method(
        payment_method
    )


# =====================================================
# Payment By Order
# =====================================================

@router.get("/order/{order_id}")
def payment_by_order(
    order_id: int,
    db: Session = Depends(get_db),
):

    service = PaymentService(db)

    return service.get_payment_by_order(
        order_id
    )


# =====================================================
# Create Payment
# =====================================================

@router.post(
    "/",
    response_model=PaymentResponse,
)
def create_payment(
    payment: PaymentCreate,
    db: Session = Depends(get_db),
):

    service = PaymentService(db)

    try:

        return service.create_payment(
            payment
        )

    except Exception as ex:

        raise HTTPException(

            status_code=400,

            detail=str(ex),

        )
    # =====================================================
# Get Payment By ID
# =====================================================

@router.get(
    "/{payment_id}",
    response_model=PaymentResponse,
)
def get_payment(
    payment_id: int,
    db: Session = Depends(get_db),
):

    service = PaymentService(db)

    try:

        return service.get_payment(
            payment_id
        )

    except Exception as ex:

        raise HTTPException(

            status_code=404,

            detail=str(ex),

        )


# =====================================================
# Get All Payments
# =====================================================

@router.get(
    "/",
    response_model=List[PaymentResponse],
)
def get_all_payments(
    db: Session = Depends(get_db),
):

    service = PaymentService(db)

    return service.get_all_payments()


# =====================================================
# Update Payment
# =====================================================

@router.put(
    "/{payment_id}",
    response_model=PaymentResponse,
)
def update_payment(
    payment_id: int,
    payment: PaymentUpdate,
    db: Session = Depends(get_db),
):

    service = PaymentService(db)

    try:

        return service.update_payment(

            payment_id,

            payment,

        )

    except Exception as ex:

        raise HTTPException(

            status_code=400,

            detail=str(ex),

        )


# =====================================================
# Refund Payment
# =====================================================

@router.post(
    "/{payment_id}/refund",
    response_model=PaymentResponse,
)
def refund_payment(
    payment_id: int,
    db: Session = Depends(get_db),
):

    service = PaymentService(db)

    try:

        return service.refund_payment(
            payment_id
        )

    except Exception as ex:

        raise HTTPException(

            status_code=400,

            detail=str(ex),

        )


# =====================================================
# Delete Payment
# =====================================================

@router.delete(
    "/{payment_id}",
)
def delete_payment(
    payment_id: int,
    db: Session = Depends(get_db),
):

    service = PaymentService(db)

    try:

        service.delete_payment(
            payment_id
        )

        return {

            "message":
                "Payment deleted successfully."

        }

    except Exception as ex:

        raise HTTPException(

            status_code=400,

            detail=str(ex),

        )