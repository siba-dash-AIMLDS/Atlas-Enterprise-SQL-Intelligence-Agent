"""
=========================================================
Enterprise AI Framework

Employee Repository

Business operations for Employee entity.

Author  : Siba Prasad Dash
Project : Atlas Enterprise SQL Intelligence Agent
=========================================================
"""

from __future__ import annotations

from typing import Optional

from sqlalchemy import func
from sqlalchemy import or_

from app.models.employee import Employee
from app.repositories.base_repository import BaseRepository


class EmployeeRepository(
    BaseRepository[Employee]
):
    """
    Employee Repository
    """

    # =====================================================
    # Get Employee By ID
    # =====================================================

    def get_by_employee_id(
        self,
        employee_id: int,
    ) -> Optional[Employee]:

        return self.get_by_id(
            Employee,
            employee_id,
        )

    # =====================================================
    # Get Employee By Code
    # =====================================================

    def get_by_employee_code(
        self,
        employee_code: str,
    ) -> Optional[Employee]:

        return (

            self.session.query(Employee)

            .filter(
                Employee.employee_code
                == employee_code
            )

            .first()

        )

    # =====================================================
    # Get Employee By Email
    # =====================================================

    def get_by_email(
        self,
        email: str,
    ) -> Optional[Employee]:

        return (

            self.session.query(Employee)

            .filter(
                Employee.email == email
            )

            .first()

        )

    # =====================================================
    # Get All Employees
    # =====================================================

    def get_all_employees(self):

        return (

            self.session.query(Employee)

            .order_by(

                Employee.first_name,

                Employee.last_name,

            )

            .all()

        )

    # =====================================================
    # Search
    # =====================================================

    def search(
        self,
        keyword: str,
    ):

        pattern = f"%{keyword}%"

        return (

            self.session.query(Employee)

            .filter(

                or_(

                    Employee.first_name.ilike(pattern),

                    Employee.last_name.ilike(pattern),

                    Employee.employee_code.ilike(pattern),

                    Employee.email.ilike(pattern),

                    Employee.designation.ilike(pattern),

                )

            )

            .all()

        )

    # =====================================================
    # Filter By Designation
    # =====================================================

    def by_designation(
        self,
        designation: str,
    ):

        return (

            self.session.query(Employee)

            .filter(

                Employee.designation
                == designation

            )

            .all()

        )

    # =====================================================
    # Filter By Region
    # =====================================================

    def by_region(
        self,
        region_id: int,
    ):

        return (

            self.session.query(Employee)

            .filter(

                Employee.region_id
                == region_id

            )

            .all()

        )
        # =====================================================
    # Statistics
    # =====================================================

    def total_employees(
        self,
    ) -> int:

        return (

            self.session.query(
                func.count(Employee.id)
            )

            .scalar()

        )

    # =====================================================
    # Employees Per Region
    # =====================================================

    def employees_per_region(
        self,
    ):

        rows = (

            self.session.query(

                Employee.region_id,

                func.count(Employee.id).label("count"),

            )

            .group_by(
                Employee.region_id
            )

            .order_by(
                Employee.region_id
            )

            .all()

        )

        return [

            {

                "region_id": row.region_id,

                "count": row.count,

            }

            for row in rows

        ]

    # =====================================================
    # Employees By Designation
    # =====================================================

    def employees_by_designation(
        self,
    ):

        rows = (

            self.session.query(

                Employee.designation,

                func.count(Employee.id).label("count"),

            )

            .group_by(
                Employee.designation
            )

            .order_by(
                Employee.designation
            )

            .all()

        )

        return [

            {

                "designation": row.designation,

                "count": row.count,

            }

            for row in rows

        ]

    # =====================================================
    # Dashboard Summary
    # =====================================================

    def dashboard_summary(
        self,
    ):

        return {

            "total_employees":
                self.total_employees(),

            "regions":
                len(
                    self.employees_per_region()
                ),

            "designations":
                len(
                    self.employees_by_designation()
                ),

        }
        # =====================================================
    # Validation
    # =====================================================

    def employee_exists(
        self,
        employee_code: str,
    ) -> bool:
        """
        Check whether an employee code already exists.
        """

        return (

            self.get_by_employee_code(
                employee_code
            )

            is not None

        )

    # =====================================================
    # Email Exists
    # =====================================================

    def email_exists(
        self,
        email: str,
    ) -> bool:
        """
        Check whether an employee email already exists.
        """

        return (

            self.get_by_email(
                email
            )

            is not None

        )

    # =====================================================
    # Dashboard Metrics
    # =====================================================

    def active_employee_count(
        self,
    ) -> int:
        """
        Total active employees.

        Currently every employee is considered active.
        This method is kept for future enhancement.
        """

        return self.total_employees()

    # =====================================================
    # Employee Count by Hire Year
    # =====================================================

    def employees_by_hire_year(
        self,
    ):

        rows = (

            self.session.query(

                func.extract(
                    "year",
                    Employee.hire_date,
                ).label("year"),

                func.count(
                    Employee.id
                ).label("count"),

            )

            .group_by("year")

            .order_by("year")

            .all()

        )

        return [

            {

                "year": int(row.year),

                "count": row.count,

            }

            for row in rows

        ]

    # =====================================================
    # Repository Health
    # =====================================================

    def repository_health(
        self,
    ) -> dict:

        return {

            "repository": "EmployeeRepository",

            "status": "Healthy",

            "records": self.total_employees(),

        }