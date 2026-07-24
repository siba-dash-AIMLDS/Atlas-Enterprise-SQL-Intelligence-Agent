"""
=========================================================
Enterprise AI Framework

Customer Service

Business Logic Layer

Author : Siba Prasad Dash
Project : Atlas Enterprise SQL Intelligence Agent
=========================================================
"""

from __future__ import annotations

from typing import List

from app.models.customer import Customer

from app.schemas.customer_schema import (
    CustomerCreate,
    CustomerUpdate,
    CustomerResponse,
)

from app.services.base_service import BaseService


class CustomerService(BaseService):
    """
    Customer Business Service
    """

    # =====================================================
    # Create Customer
    # =====================================================

    def create_customer(
        self,
        customer_data: CustomerCreate,
    ) -> CustomerResponse:

        if self.customer_repo.customer_code_exists(
            customer_data.customer_code
        ):
            raise ValueError(
                "Customer code already exists."
            )

        if self.customer_repo.email_exists(
            customer_data.email
        ):
            raise ValueError(
                "Customer email already exists."
            )

        customer = Customer(
            **customer_data.model_dump()
        )

        self.customer_repo.add(customer)

        self.commit()

        return CustomerResponse.model_validate(
            customer
        )

    # =====================================================
    # Get Customer
    # =====================================================

    def get_customer(
        self,
        customer_id: int,
    ) -> CustomerResponse:

        customer = self.require_customer(
            customer_id
        )

        return CustomerResponse.model_validate(
            customer
        )

    # =====================================================
    # Get By Customer Code
    # =====================================================

    def get_customer_by_code(
        self,
        customer_code: str,
    ) -> CustomerResponse:

        customer = self.customer_repo.get_by_customer_code(
            customer_code
        )

        if customer is None:

            raise ValueError(
                "Customer not found."
            )

        return CustomerResponse.model_validate(
            customer
        )

    # =====================================================
    # Get By Email
    # =====================================================

    def get_customer_by_email(
        self,
        email: str,
    ) -> CustomerResponse:

        customer = self.customer_repo.get_by_email(
            email
        )

        if customer is None:

            raise ValueError(
                "Customer not found."
            )

        return CustomerResponse.model_validate(
            customer
        )

    # =====================================================
    # Get All Customers
    # =====================================================

    def get_all_customers(
        self,
    ) -> List[CustomerResponse]:

        customers = self.customer_repo.get_all_customers()

        return [
            CustomerResponse.model_validate(c)
            for c in customers
        ]

    # =====================================================
    # Search
    # =====================================================

    def search(
        self,
        keyword: str,
    ) -> List[CustomerResponse]:

        customers = self.customer_repo.search(
            keyword
        )

        return [
            CustomerResponse.model_validate(c)
            for c in customers
        ]

    # =====================================================
    # Update Customer
    # =====================================================

    def update_customer(
        self,
        customer_id: int,
        customer_data: CustomerUpdate,
    ) -> CustomerResponse:

        customer = self.require_customer(
            customer_id
        )

        update_data = customer_data.model_dump(
            exclude_unset=True
        )

        for field, value in update_data.items():

            setattr(
                customer,
                field,
                value,
            )

        self.customer_repo.update(
            customer
        )

        self.commit()

        return CustomerResponse.model_validate(
            customer
        )

    # =====================================================
    # Delete Customer
    # =====================================================

    def delete_customer(
        self,
        customer_id: int,
    ) -> bool:

        customer = self.require_customer(
            customer_id
        )

        self.customer_repo.delete(
            customer
        )

        self.commit()

        return True

    # =====================================================
    # Customers By City
    # =====================================================

    def customers_by_city(
        self,
        city: str,
    ):

        return self.customer_repo.by_city(
            city
        )

    # =====================================================
    # Customers By State
    # =====================================================

    def customers_by_state(
        self,
        state: str,
    ):

        return self.customer_repo.by_state(
            state
        )

    # =====================================================
    # Customers By Country
    # =====================================================

    def customers_by_country(
        self,
        country: str,
    ):

        return self.customer_repo.by_country(
            country
        )

    # =====================================================
    # Customers By Region
    # =====================================================

    def customers_by_region(
        self,
        region_id: int,
    ):

        return self.customer_repo.by_region(
            region_id
        )

    # =====================================================
    # Dashboard Summary
    # =====================================================

    def dashboard_summary(
        self,
    ):

        return self.customer_repo.dashboard_summary()

    # =====================================================
    # Statistics
    # =====================================================

    def total_customers(
        self,
    ):

        return self.customer_repo.total_customers()

    def customers_per_region(
        self,
    ):

        return self.customer_repo.customers_per_region()

    def customers_per_city(
        self,
    ):

        return self.customer_repo.customers_per_city()