"""
=========================================================
Enterprise AI Framework

Customer API

REST Endpoints

Author : Siba Prasad Dash
Project : Atlas Enterprise SQL Intelligence Agent
=========================================================
"""

from typing import List

from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.api.dependencies import get_db

from app.schemas.customer_schema import (
    CustomerCreate,
    CustomerResponse,
    CustomerUpdate,
)

from app.services.customer_service import CustomerService


router = APIRouter(
    prefix="/customers",
    tags=["Customers"],
)

# =========================================================
# Create Customer
# =========================================================

@router.post(
    "/",
    response_model=CustomerResponse,
)
def create_customer(
    customer: CustomerCreate,
    db: Session = Depends(get_db),
):

    service = CustomerService(db)

    try:

        return service.create_customer(customer)

    except Exception as ex:

        raise HTTPException(
            status_code=400,
            detail=str(ex),
        )


# =========================================================
# Get All Customers
# =========================================================

@router.get(
    "/",
    response_model=List[CustomerResponse],
)
def get_all_customers(
    db: Session = Depends(get_db),
):

    service = CustomerService(db)

    return service.get_all_customers()


# =========================================================
# Search Customers
# =========================================================

@router.get(
    "/search/{keyword}",
    response_model=List[CustomerResponse],
)
def search_customer(
    keyword: str,
    db: Session = Depends(get_db),
):

    service = CustomerService(db)

    return service.search(keyword)


# =========================================================
# Dashboard Summary
# =========================================================

@router.get("/dashboard/summary")
def dashboard_summary(
    db: Session = Depends(get_db),
):

    service = CustomerService(db)

    return service.dashboard_summary()


# =========================================================
# Customers By City
# =========================================================

@router.get(
    "/city/{city}",
    response_model=List[CustomerResponse],
)
def customers_by_city(
    city: str,
    db: Session = Depends(get_db),
):

    service = CustomerService(db)

    return service.customers_by_city(city)


# =========================================================
# Customers By State
# =========================================================

@router.get(
    "/state/{state}",
    response_model=List[CustomerResponse],
)
def customers_by_state(
    state: str,
    db: Session = Depends(get_db),
):

    service = CustomerService(db)

    return service.customers_by_state(state)


# =========================================================
# Customers By Country
# =========================================================

@router.get(
    "/country/{country}",
    response_model=List[CustomerResponse],
)
def customers_by_country(
    country: str,
    db: Session = Depends(get_db),
):

    service = CustomerService(db)

    return service.customers_by_country(country)


# =========================================================
# Customers By Region
# =========================================================

@router.get(
    "/region/{region_id}",
    response_model=List[CustomerResponse],
)
def customers_by_region(
    region_id: int,
    db: Session = Depends(get_db),
):

    service = CustomerService(db)

    return service.customers_by_region(region_id)


# =========================================================
# Statistics
# =========================================================

@router.get("/statistics")
def statistics(
    db: Session = Depends(get_db),
):

    service = CustomerService(db)

    return {

        "total_customers":
            service.total_customers(),

        "customers_per_region":
            service.customers_per_region(),

        "customers_per_city":
            service.customers_per_city(),

    }


# =========================================================
# Update Customer
# =========================================================

@router.put(
    "/{customer_id}",
    response_model=CustomerResponse,
)
def update_customer(
    customer_id: int,
    customer: CustomerUpdate,
    db: Session = Depends(get_db),
):

    service = CustomerService(db)

    try:

        return service.update_customer(
            customer_id,
            customer,
        )

    except Exception as ex:

        raise HTTPException(
            status_code=400,
            detail=str(ex),
        )


# =========================================================
# Delete Customer
# =========================================================

@router.delete("/{customer_id}")
def delete_customer(
    customer_id: int,
    db: Session = Depends(get_db),
):

    service = CustomerService(db)

    try:

        service.delete_customer(customer_id)

        return {

            "message":
                "Customer deleted successfully."

        }

    except Exception as ex:

        raise HTTPException(
            status_code=400,
            detail=str(ex),
        )


# =========================================================
# Get Customer By ID
#
# IMPORTANT:
# Keep this endpoint LAST because it uses a path parameter
# that would otherwise match routes such as:
#
#   /search/{keyword}
#   /statistics
#   /dashboard/summary
#
# =========================================================

@router.get(
    "/{customer_id}",
    response_model=CustomerResponse,
)
def get_customer(
    customer_id: int,
    db: Session = Depends(get_db),
):

    service = CustomerService(db)

    try:

        return service.get_customer(customer_id)

    except Exception as ex:

        raise HTTPException(
            status_code=404,
            detail=str(ex),
        )