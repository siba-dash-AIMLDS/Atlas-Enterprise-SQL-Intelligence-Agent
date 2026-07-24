"""
=========================================================
Enterprise AI Framework

Employee Service

Business logic layer for Employee operations.

Author : Siba Prasad Dash
Project : Atlas Enterprise SQL Intelligence Agent

Responsibilities
----------------
- Employee business rules
- Validation
- Repository orchestration
- DTO conversion
- Transaction handling
- Logging
=========================================================
"""

from __future__ import annotations

from typing import List

from app.models.employee import Employee

from app.schemas.employee_schema import (
    EmployeeCreate,
    EmployeeUpdate,
    EmployeeResponse,
)

from app.services.base_service import BaseService


class EmployeeService(BaseService):
    """
    Employee Business Service.
    """

    # =====================================================
    # Create Employee
    # =====================================================

    def create_employee(
        self,
        employee_data: EmployeeCreate,
    ) -> EmployeeResponse:

        self.logger.info(
            "Creating employee %s",
            employee_data.employee_code,
        )

        if self.employee_repo.employee_exists(
            employee_data.employee_code
        ):

            raise ValueError(
                "Employee code already exists."
            )

        if self.employee_repo.get_by_email(
            employee_data.email
        ):

            raise ValueError(
                "Employee email already exists."
            )

        employee = Employee(
            **employee_data.model_dump()
        )

        self.employee_repo.add(employee)

        self.commit()

        self.logger.info(
            "Employee created successfully ID=%s",
            employee.id,
        )

        return EmployeeResponse.model_validate(
            employee
        )

    # =====================================================
    # Get Employee
    # =====================================================

    def get_employee(
        self,
        employee_id: int,
    ) -> EmployeeResponse:

        employee = (
            self.employee_repo
            .get_by_employee_id(employee_id)
        )

        if employee is None:

            raise ValueError(
                "Employee not found."
            )

        return EmployeeResponse.model_validate(
            employee
        )

    # =====================================================
    # Get Employee By Code
    # =====================================================

    def get_employee_by_code(
        self,
        employee_code: str,
    ) -> EmployeeResponse:

        employee = (
            self.employee_repo
            .get_by_employee_code(
                employee_code
            )
        )

        if employee is None:

            raise ValueError(
                "Employee not found."
            )

        return EmployeeResponse.model_validate(
            employee
        )

    # =====================================================
    # Get Employee By Email
    # =====================================================

    def get_employee_by_email(
        self,
        email: str,
    ) -> EmployeeResponse:

        employee = (
            self.employee_repo
            .get_by_email(email)
        )

        if employee is None:

            raise ValueError(
                "Employee not found."
            )

        return EmployeeResponse.model_validate(
            employee
        )

    # =====================================================
    # Get All Employees
    # =====================================================

    def get_all_employees(
        self,
    ) -> List[EmployeeResponse]:

        employees = (
            self.employee_repo
            .get_all_employees()
        )

        return [

            EmployeeResponse.model_validate(
                employee
            )

            for employee in employees

        ]

    # =====================================================
    # Search Employees
    # =====================================================

    def search(
        self,
        keyword: str,
    ) -> List[EmployeeResponse]:

        employees = (
            self.employee_repo.search(
                keyword
            )
        )

        return [

            EmployeeResponse.model_validate(
                employee
            )

            for employee in employees

        ]
        # =====================================================
    # Update Employee
    # =====================================================

    def update_employee(
        self,
        employee_id: int,
        employee_data: EmployeeUpdate,
    ) -> EmployeeResponse:

        employee = self.require_employee(
            employee_id
        )

        update_data = employee_data.model_dump(
            exclude_unset=True
        )

        for field, value in update_data.items():

            setattr(
                employee,
                field,
                value,
            )

        self.employee_repo.update(
            employee
        )

        self.commit()

        self.logger.info(
            "Employee updated successfully ID=%s",
            employee.id,
        )

        return EmployeeResponse.model_validate(
            employee
        )

    # =====================================================
    # Delete Employee
    # =====================================================

    def delete_employee(
        self,
        employee_id: int,
    ) -> bool:

        employee = self.require_employee(
            employee_id
        )

        self.employee_repo.delete(
            employee
        )

        self.commit()

        self.logger.info(
            "Employee deleted successfully ID=%s",
            employee.id,
        )

        return True

    # =====================================================
    # Employee By Designation
    # =====================================================

    def employees_by_designation(
        self,
        designation: str,
    ) -> List[EmployeeResponse]:

        employees = (
            self.employee_repo.by_designation(
                designation
            )
        )

        return [

            EmployeeResponse.model_validate(
                employee
            )

            for employee in employees

        ]

    # =====================================================
    # Employee By Region
    # =====================================================

    def employees_by_region(
        self,
        region_id: int,
    ) -> List[EmployeeResponse]:

        employees = (
            self.employee_repo.by_region(
                region_id
            )
        )

        return [

            EmployeeResponse.model_validate(
                employee
            )

            for employee in employees

        ]

    # =====================================================
    # Dashboard Summary
    # =====================================================

    def dashboard_summary(
        self,
    ) -> dict:

        return (
            self.employee_repo
            .dashboard_summary()
        )

    # =====================================================
    # Wrapper Methods
    # (Keeps API naming consistent)
    # =====================================================

    def by_designation(
        self,
        designation: str,
    ) -> List[EmployeeResponse]:

        return self.employees_by_designation(
            designation
        )

    def by_region(
        self,
        region_id: int,
    ) -> List[EmployeeResponse]:

        return self.employees_by_region(
            region_id
        )
        # =====================================================
    # Statistics
    # =====================================================

    def total_employees(
        self,
    ) -> int:
        """
        Total Employees
        """

        return (
            self.employee_repo
            .total_employees()
        )

    def employees_per_region(
        self,
    ):
        """
        Employees Per Region
        """

        return (
            self.employee_repo
            .employees_per_region()
        )

    def employees_by_designation_statistics(
        self,
    ):
        """
        Employee count by designation.
        (Used for Statistics API)
        """

        return (
            self.employee_repo
            .employees_by_designation()
        )

    # =====================================================
    # Compatibility Wrapper
    # =====================================================

    def employees_by_designation(
        self,
        designation: str | None = None,
    ):
        """
        Supports both:

        GET /designation/{designation}

        and

        Statistics API
        """

        if designation is None:

            return (
                self.employee_repo
                .employees_by_designation()
            )

        employees = (
            self.employee_repo
            .by_designation(
                designation
            )
        )

        return [

            EmployeeResponse.model_validate(
                employee
            )

            for employee in employees

        ]

    # =====================================================
    # Require Employee
    # =====================================================

    def require_employee(
        self,
        employee_id: int,
    ) -> Employee:

        employee = (
            self.employee_repo
            .get_by_employee_id(
                employee_id
            )
        )

        if employee is None:

            raise ValueError(
                f"Employee {employee_id} not found."
            )

        return employee