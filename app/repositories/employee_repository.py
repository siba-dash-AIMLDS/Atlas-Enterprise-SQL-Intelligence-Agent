"""
=============================================================
Enterprise AI Framework
Employee Repository
=============================================================

Business operations for Employee entity.

Author  : Siba Prasad Dash
Version : 1.0
=============================================================
"""

from __future__ import annotations

from typing import Optional

from sqlalchemy import func
from sqlalchemy import or_

from app.models.employee import Employee
from app.repositories.base_repository import BaseRepository


class EmployeeRepository(BaseRepository[Employee]):
    """
    Employee Repository
    """

    # --------------------------------------------------
    # Retrieval
    # --------------------------------------------------

    def get_by_employee_id(
        self,
        employee_id: int,
    ) -> Optional[Employee]:

        return self.get_by_id(
            Employee,
            employee_id,
        )

    def get_by_employee_code(
        self,
        employee_code: str,
    ) -> Optional[Employee]:

        return (
            self.session.query(Employee)
            .filter(
                Employee.employee_code == employee_code
            )
            .first()
        )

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

    def get_all_employees(self):

        return (
            self.session.query(Employee)
            .order_by(
                Employee.first_name,
                Employee.last_name,
            )
            .all()
        )

    # --------------------------------------------------
    # Search
    # --------------------------------------------------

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

    # --------------------------------------------------
    # Filters
    # --------------------------------------------------

    def by_designation(
        self,
        designation: str,
    ):

        return (
            self.session.query(Employee)
            .filter(
                Employee.designation == designation
            )
            .all()
        )

    def by_region(
        self,
        region_id: int,
    ):

        return (
            self.session.query(Employee)
            .filter(
                Employee.region_id == region_id
            )
            .all()
        )

    # --------------------------------------------------
    # Statistics
    # --------------------------------------------------

    def total_employees(self):

        return (
            self.session.query(
                func.count(Employee.id)
            )
            .scalar()
        )

    def employees_per_region(self):

        return (
            self.session.query(
                Employee.region_id,
                func.count(Employee.id),
            )
            .group_by(Employee.region_id)
            .all()
        )

    def employees_by_designation(self):

        return (
            self.session.query(
                Employee.designation,
                func.count(Employee.id),
            )
            .group_by(Employee.designation)
            .order_by(Employee.designation)
            .all()
        )

    # --------------------------------------------------
    # Validation
    # --------------------------------------------------

    def employee_exists(
        self,
        employee_code: str,
    ) -> bool:

        return (
            self.get_by_employee_code(
                employee_code
            )
            is not None
        )

    # --------------------------------------------------
    # Dashboard
    # --------------------------------------------------

    def dashboard_summary(self):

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