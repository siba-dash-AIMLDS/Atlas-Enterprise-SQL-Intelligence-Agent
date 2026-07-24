"""
=============================================================
Enterprise AI Framework
Customer Repository
=============================================================

Business operations for Customer entity.

Author  : Siba Prasad Dash
Version : 1.0
=============================================================
"""

from __future__ import annotations

from typing import Optional

from sqlalchemy import func
from sqlalchemy import or_

from app.models.customer import Customer
from app.repositories.base_repository import BaseRepository


class CustomerRepository(BaseRepository[Customer]):
    """
    Customer Repository

    Contains all customer-specific database operations.
    """

    # --------------------------------------------------
    # Retrieval
    # --------------------------------------------------

    def get_by_customer_id(
        self,
        customer_id: int,
    ) -> Optional[Customer]:

        return self.get_by_id(
            Customer,
            customer_id,
        )

    def get_by_customer_code(
        self,
        customer_code: str,
    ) -> Optional[Customer]:

        return (
            self.session.query(Customer)
            .filter(
                Customer.customer_code == customer_code
            )
            .first()
        )

    def get_by_email(
        self,
        email: str,
    ) -> Optional[Customer]:

        return (
            self.session.query(Customer)
            .filter(
                Customer.email == email
            )
            .first()
        )

    def get_all_customers(self):

        return (
            self.session.query(Customer)
            .order_by(
                Customer.first_name,
                Customer.last_name,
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
            self.session.query(Customer)
            .filter(
                or_(
                    Customer.first_name.ilike(pattern),
                    Customer.last_name.ilike(pattern),
                    Customer.customer_code.ilike(pattern),
                    Customer.email.ilike(pattern),
                )
            )
            .all()
        )

    def by_city(
        self,
        city: str,
    ):

        return (
            self.session.query(Customer)
            .filter(Customer.city == city)
            .all()
        )

    def by_state(
        self,
        state: str,
    ):

        return (
            self.session.query(Customer)
            .filter(Customer.state == state)
            .all()
        )

    def by_country(
        self,
        country: str,
    ):

        return (
            self.session.query(Customer)
            .filter(Customer.country == country)
            .all()
        )

    def by_region(
        self,
        region_id: int,
    ):

        return (
            self.session.query(Customer)
            .filter(Customer.region_id == region_id)
            .all()
        )

    # --------------------------------------------------
    # Statistics
    # --------------------------------------------------

    def total_customers(self) -> int:

        return (
            self.session.query(
                func.count(Customer.id)
            )
            .scalar()
        )

    def customers_per_region(self):

        rows = (
            self.session.query(
                Customer.region_id,
                func.count(Customer.id).label("count"),
            )
            .group_by(Customer.region_id)
            .all()
        )

        return [
            {
                "region_id": row.region_id,
                "count": row.count,
            }
            for row in rows
        ]

    def customers_per_city(self):

        

        rows = (
            self.session.query(
                Customer.city,
                func.count(Customer.id).label("count"),
            )
            .group_by(Customer.city)
            .order_by(Customer.city)
            .all()
        )

        return [
            {
                "city": row.city,
                "count": row.count,
            }
            for row in rows
        ]

    # --------------------------------------------------
    # Validation
    # --------------------------------------------------

    def email_exists(
        self,
        email: str,
    ) -> bool:

        return self.get_by_email(email) is not None

    def customer_code_exists(
        self,
        customer_code: str,
    ) -> bool:

        return (
            self.get_by_customer_code(
                customer_code
            )
            is not None
        )

    # --------------------------------------------------
    # Dashboard
    # --------------------------------------------------

    def dashboard_summary(self):

        return {

            "total_customers":
                self.total_customers(),

            "regions":
                len(
                    self.customers_per_region()
                ),

            "cities":
                len(
                    self.customers_per_city()
                ),

        }