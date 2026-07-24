"""
=========================================================
Enterprise AI Framework

Employee REST API

Author : Siba Prasad Dash
Project : Atlas Enterprise SQL Intelligence Agent

Description
-----------
REST API endpoints for Employee Management.
=========================================================
"""

from __future__ import annotations

from typing import List

from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.api.dependencies import get_db

from app.schemas.employee_schema import (
    EmployeeCreate,
    EmployeeResponse,
    EmployeeUpdate,
)

from app.services.employee_service import EmployeeService


router = APIRouter(

    prefix="/employees",

    tags=["Employees"],

)

# =====================================================
# Dashboard
# (Must come BEFORE /{employee_id})
# =====================================================

@router.get("/dashboard")
def dashboard(
    db: Session = Depends(get_db),
):

    service = EmployeeService(db)

    return service.dashboard_summary()


# =====================================================
# Statistics
# =====================================================

@router.get("/statistics")
def statistics(
    db: Session = Depends(get_db),
):

    service = EmployeeService(db)

    return {

        "total_employees":
            service.total_employees(),

        "employees_per_region":
            service.employees_per_region(),

        "employees_by_designation":
            service.employees_by_designation_statistics(),

    }


# =====================================================
# Search Employee
# =====================================================

@router.get("/search/{keyword}")
def search_employee(
    keyword: str,
    db: Session = Depends(get_db),
):

    service = EmployeeService(db)

    return service.search(keyword)


# =====================================================
# Employee By Designation
# =====================================================

@router.get("/designation/{designation}")
def by_designation(
    designation: str,
    db: Session = Depends(get_db),
):

    service = EmployeeService(db)

    return service.by_designation(
        designation
    )


# =====================================================
# Employee By Region
# =====================================================

@router.get("/region/{region_id}")
def by_region(
    region_id: int,
    db: Session = Depends(get_db),
):

    service = EmployeeService(db)

    return service.by_region(
        region_id
    )


# =====================================================
# Create Employee
# =====================================================

@router.post(
    "/",
    response_model=EmployeeResponse,
)
def create_employee(
    employee: EmployeeCreate,
    db: Session = Depends(get_db),
):

    service = EmployeeService(db)

    try:

        return service.create_employee(
            employee
        )

    except Exception as ex:

        raise HTTPException(

            status_code=400,

            detail=str(ex),

        )
    # =====================================================
# Get Employee By ID
# =====================================================

@router.get(
    "/{employee_id}",
    response_model=EmployeeResponse,
)
def get_employee(
    employee_id: int,
    db: Session = Depends(get_db),
):

    service = EmployeeService(db)

    try:

        return service.get_employee(
            employee_id
        )

    except Exception as ex:

        raise HTTPException(

            status_code=404,

            detail=str(ex),

        )


# =====================================================
# Get All Employees
# =====================================================

@router.get(
    "/",
    response_model=List[EmployeeResponse],
)
def get_all_employees(
    db: Session = Depends(get_db),
):

    service = EmployeeService(db)

    return service.get_all_employees()


# =====================================================
# Update Employee
# =====================================================

@router.put(
    "/{employee_id}",
    response_model=EmployeeResponse,
)
def update_employee(
    employee_id: int,
    employee: EmployeeUpdate,
    db: Session = Depends(get_db),
):

    service = EmployeeService(db)

    try:

        return service.update_employee(

            employee_id,

            employee,

        )

    except Exception as ex:

        raise HTTPException(

            status_code=400,

            detail=str(ex),

        )


# =====================================================
# Delete Employee
# =====================================================

@router.delete(
    "/{employee_id}",
)
def delete_employee(
    employee_id: int,
    db: Session = Depends(get_db),
):

    service = EmployeeService(db)

    try:

        service.delete_employee(
            employee_id
        )

        return {

            "message":
                "Employee deleted successfully."

        }

    except Exception as ex:

        raise HTTPException(

            status_code=400,

            detail=str(ex),

        )