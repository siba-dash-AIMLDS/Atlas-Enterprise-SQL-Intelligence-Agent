"""
=========================================================
Enterprise AI Framework

Customer Service

Business logic layer for Customer operations.

Author : Siba Prasad Dash
Version : 1.0

Responsibilities
----------------
- Customer business rules
- Validation
- Repository orchestration
- DTO conversion
- Transaction handling
- Logging
=========================================================
"""

from __future__ import annotations


from typing import List
from typing import Optional


from app.models.customer import Customer

from app.schemas.customer_schema import (
    CustomerCreate,
    CustomerUpdate,
    CustomerResponse,
)

from app.services.base_service import BaseService


class CustomerService(BaseService):
    """
    Customer Business Service.
    """

    # =====================================================
    # Create Customer
    # =====================================================

    def create_customer(
        self,
        customer_data: CustomerCreate,
    ) -> CustomerResponse:
        """
        Create new customer.
        """

        self.logger.info(
            "Creating customer %s",
            customer_data.customer_code,
        )

        # Duplicate validation

        if self.uow.customer.customer_code_exists(
            customer_data.customer_code
        ):

            raise ValueError(
                "Customer code already exists."
            )


        if self.uow.customer.email_exists(
            customer_data.email
        ):

            raise ValueError(
                "Customer email already exists."
            )


        customer = Customer(
            **customer_data.model_dump()
        )


        self.uow.customer.add(
            customer
        )


        self.uow.commit()


        self.logger.info(
            "Customer created successfully ID=%s",
            customer.id,
        )


        return CustomerResponse.model_validate(
            customer
        )


    # =====================================================
    # Get Customer By ID
    # =====================================================

    def get_customer(
        self,
        customer_id: int,
    ) -> CustomerResponse:

        customer = (
            self.uow.customer
            .get_by_customer_id(
                customer_id
            )
        )


        if customer is None:

            raise ValueError(
                "Customer not found."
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


        customer = (
            self.uow.customer
            .get_by_customer_code(
                customer_code
            )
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


        customer = (
            self.uow.customer
            .get_by_email(
                email
            )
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


        customers = (
            self.uow.customer
            .get_all_customers()
        )


        return [

            CustomerResponse.model_validate(
                customer
            )

            for customer in customers

        ]


    # =====================================================
    # Search
    # =====================================================

    def search_customers(
        self,
        keyword: str,
    ) -> List[CustomerResponse]:


        customers = (
            self.uow.customer
            .search(
                keyword
            )
        )


        return [

            CustomerResponse.model_validate(
                customer
            )

            for customer in customers

        ]


    # =====================================================
    # Update Customer
    # =====================================================

    def update_customer(
        self,
        customer_id: int,
        customer_data: CustomerUpdate,
    ) -> CustomerResponse:


        customer = (
            self.uow.customer
            .get_by_customer_id(
                customer_id
            )
        )


        if customer is None:

            raise ValueError(
                "Customer not found."
            )


        update_data = (
            customer_data
            .model_dump(
                exclude_unset=True
            )
        )


        for field, value in update_data.items():

            setattr(
                customer,
                field,
                value,
            )


        self.uow.customer.update(
            customer
        )


        self.uow.commit()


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


        customer = (
            self.uow.customer
            .get_by_customer_id(
                customer_id
            )
        )


        if customer is None:

            return False


        self.uow.customer.delete(
            customer
        )


        self.uow.commit()


        return True


    # =====================================================
    # Region Filtering
    # =====================================================

    def customers_by_region(
        self,
        region_id: int,
    ) -> List[CustomerResponse]:


        customers = (
            self.uow.customer
            .by_region(
                region_id
            )
        )


        return [

            CustomerResponse.model_validate(
                customer
            )

            for customer in customers

        ]


    # =====================================================
    # Dashboard Summary
    # =====================================================

    def customer_dashboard(
        self,
    ) -> dict:


        return (
            self.uow.customer
            .dashboard_summary()
        )