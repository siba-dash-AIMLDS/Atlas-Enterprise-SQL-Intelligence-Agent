"""
=========================================================
Enterprise AI Framework

Order REST API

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

from app.schemas.order_schema import (
    OrderCreate,
    OrderResponse,
    OrderStatusUpdate,
    OrderUpdate,
)

from app.services.order_service import OrderService


router = APIRouter(

    prefix="/orders",

    tags=["Orders"],

)

# =====================================================
# Dashboard
# =====================================================

@router.get("/dashboard")
def dashboard(
    db: Session = Depends(get_db),
):

    service = OrderService(db)

    return service.dashboard_summary()


# =====================================================
# Statistics
# =====================================================

@router.get("/statistics")
def statistics(
    db: Session = Depends(get_db),
):

    service = OrderService(db)

    return service.statistics()


# =====================================================
# Analytics
# =====================================================

@router.get("/analytics")
def analytics(
    db: Session = Depends(get_db),
):

    service = OrderService(db)

    return service.analytics_summary()


# =====================================================
# Orders By Customer
# =====================================================

@router.get("/customer/{customer_id}")
def orders_by_customer(
    customer_id: int,
    db: Session = Depends(get_db),
):

    service = OrderService(db)

    return service.get_orders_by_customer(
        customer_id
    )


# =====================================================
# Orders By Employee
# =====================================================

@router.get("/employee/{employee_id}")
def orders_by_employee(
    employee_id: int,
    db: Session = Depends(get_db),
):

    service = OrderService(db)

    return service.get_orders_by_employee(
        employee_id
    )


# =====================================================
# Orders By Status
# =====================================================

@router.get("/status/{order_status}")
def orders_by_status(
    order_status: str,
    db: Session = Depends(get_db),
):

    service = OrderService(db)

    return service.get_orders_by_status(
        order_status
    )


# =====================================================
# Create Order
# =====================================================

@router.post(
    "/",
    response_model=OrderResponse,
)
def create_order(
    order: OrderCreate,
    db: Session = Depends(get_db),
):

    service = OrderService(db)

    try:

        return service.create_order(
            order
        )

    except Exception as ex:

        raise HTTPException(

            status_code=400,

            detail=str(ex),

        )
    # =====================================================
# Get Order By ID
# =====================================================

@router.get(
    "/{order_id}",
    response_model=OrderResponse,
)
def get_order(
    order_id: int,
    db: Session = Depends(get_db),
):

    service = OrderService(db)

    try:

        return service.get_order(
            order_id
        )

    except Exception as ex:

        raise HTTPException(

            status_code=404,

            detail=str(ex),

        )


# =====================================================
# Get All Orders
# =====================================================

@router.get(
    "/",
    response_model=List[OrderResponse],
)
def get_all_orders(
    db: Session = Depends(get_db),
):

    service = OrderService(db)

    return service.get_all_orders()


# =====================================================
# Update Order
# =====================================================

@router.put(
    "/{order_id}",
    response_model=OrderResponse,
)
def update_order(
    order_id: int,
    order: OrderUpdate,
    db: Session = Depends(get_db),
):

    service = OrderService(db)

    try:

        return service.update_order(

            order_id,

            order,

        )

    except Exception as ex:

        raise HTTPException(

            status_code=400,

            detail=str(ex),

        )


# =====================================================
# Update Order Status
# =====================================================

@router.patch(
    "/{order_id}/status",
    response_model=OrderResponse,
)
def update_status(
    order_id: int,
    status: OrderStatusUpdate,
    db: Session = Depends(get_db),
):

    service = OrderService(db)

    try:

        return service.update_status(

            order_id,

            status.order_status,

        )

    except Exception as ex:

        raise HTTPException(

            status_code=400,

            detail=str(ex),

        )


# =====================================================
# Cancel Order
# =====================================================

@router.post(
    "/{order_id}/cancel",
)
def cancel_order(
    order_id: int,
    db: Session = Depends(get_db),
):

    service = OrderService(db)

    try:

        service.cancel_order(
            order_id
        )

        return {

            "message":
                "Order cancelled successfully."

        }

    except Exception as ex:

        raise HTTPException(

            status_code=400,

            detail=str(ex),

        )


# =====================================================
# Delete Order
# =====================================================

@router.delete(
    "/{order_id}",
)
def delete_order(
    order_id: int,
    db: Session = Depends(get_db),
):

    service = OrderService(db)

    try:

        service.delete_order(
            order_id
        )

        return {

            "message":
                "Order deleted successfully."

        }

    except Exception as ex:

        raise HTTPException(

            status_code=400,

            detail=str(ex),

        )