"""
=========================================================
Enterprise AI Framework

Employee Service

Business logic layer for Employee operations.

Author : Siba Prasad Dash
Version : 1.0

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
        """
        Create a new employee.
        """

        self.logger.info(
            "Creating employee %s",
            employee_data.employee_code,
        )

        # Duplicate employee code check

        if self.uow.employee.employee_exists(
            employee_data.employee_code
        ):

            raise ValueError(
                "Employee code already exists."
            )


        # Duplicate email check

        if self.uow.employee.get_by_email(
            employee_data.email
        ):

            raise ValueError(
                "Employee email already exists."
            )


        employee = Employee(
            **employee_data.model_dump()
        )


        self.uow.employee.add(
            employee
        )


        self.uow.commit()


        self.logger.info(
            "Employee created successfully ID=%s",
            employee.id,
        )


        return EmployeeResponse.model_validate(
            employee
        )


    # =====================================================
    # Get Employee By ID
    # =====================================================

    def get_employee(
        self,
        employee_id: int,
    ) -> EmployeeResponse:
        """
        Retrieve employee by ID.
        """

        employee = (
            self.uow.employee
            .get_by_employee_id(
                employee_id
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
    # Get By Employee Code
    # =====================================================

    def get_employee_by_code(
        self,
        employee_code: str,
    ) -> EmployeeResponse:


        employee = (
            self.uow.employee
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
    # Get By Email
    # =====================================================

    def get_employee_by_email(
        self,
        email: str,
    ) -> EmployeeResponse:


        employee = (
            self.uow.employee
            .get_by_email(
                email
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
    # Get All Employees
    # =====================================================

    def get_all_employees(
        self,
    ) -> List[EmployeeResponse]:


        employees = (
            self.uow.employee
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

    def search_employees(
        self,
        keyword: str,
    ) -> List[EmployeeResponse]:


        employees = (
            self.uow.employee
            .search(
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
    # Filter By Designation
    # =====================================================

    def employees_by_designation(
        self,
        designation: str,
    ) -> List[EmployeeResponse]:


        employees = (
            self.uow.employee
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
    # Filter By Region
    # =====================================================

    def employees_by_region(
        self,
        region_id: int,
    ) -> List[EmployeeResponse]:


        employees = (
            self.uow.employee
            .by_region(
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
    # Update Employee
    # =====================================================

    def update_employee(
        self,
        employee_id: int,
        employee_data: EmployeeUpdate,
    ) -> EmployeeResponse:


        employee = (
            self.uow.employee
            .get_by_employee_id(
                employee_id
            )
        )


        if employee is None:

            raise ValueError(
                "Employee not found."
            )


        update_data = (
            employee_data
            .model_dump(
                exclude_unset=True
            )
        )


        for field, value in update_data.items():

            setattr(
                employee,
                field,
                value,
            )


        self.uow.employee.update(
            employee
        )


        self.uow.commit()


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


        employee = (
            self.uow.employee
            .get_by_employee_id(
                employee_id
            )
        )


        if employee is None:

            return False


        self.uow.employee.delete(
            employee
        )


        self.uow.commit()


        return True


    # =====================================================
    # Dashboard Summary
    # =====================================================

    def employee_dashboard(
        self,
    ) -> dict:


        return (
            self.uow.employee
            .dashboard_summary()
        )