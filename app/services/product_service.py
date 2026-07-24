"""
=========================================================
Enterprise AI Framework

Product Service

Business logic layer for Product operations.

Author : Siba Prasad Dash
Project : Atlas Enterprise SQL Intelligence Agent

Responsibilities
----------------
- Product business rules
- Validation
- Repository orchestration
- DTO conversion
- Transaction handling
- Logging
=========================================================
"""

from __future__ import annotations

from typing import List

from app.models.product import Product

from app.schemas.product_schema import (
    ProductCreate,
    ProductUpdate,
    ProductResponse,
)

from app.services.base_service import BaseService


class ProductService(BaseService):
    """
    Product Business Service.
    """

    # =====================================================
    # Create Product
    # =====================================================

    def create_product(
        self,
        product_data: ProductCreate,
    ) -> ProductResponse:

        self.logger.info(
            "Creating product %s",
            product_data.product_code,
        )

        if self.product_repo.product_exists(
            product_data.product_code
        ):

            raise ValueError(
                "Product code already exists."
            )

        if not self.product_repo.category_exists(
            product_data.category_id
        ):

            raise ValueError(
                "Invalid Category."
            )

        if not self.product_repo.supplier_exists(
            product_data.supplier_id
        ):

            raise ValueError(
                "Invalid Supplier."
            )

        product = Product(
            **product_data.model_dump()
        )

        self.product_repo.add(
            product
        )

        self.commit()

        self.logger.info(
            "Product created successfully ID=%s",
            product.id,
        )

        return ProductResponse.model_validate(
            product
        )

    # =====================================================
    # Get Product
    # =====================================================

    def get_product(
        self,
        product_id: int,
    ) -> ProductResponse:

        product = (
            self.product_repo
            .get_by_product_id(
                product_id
            )
        )

        if product is None:

            raise ValueError(
                "Product not found."
            )

        return ProductResponse.model_validate(
            product
        )

    # =====================================================
    # Get Product By Code
    # =====================================================

    def get_product_by_code(
        self,
        product_code: str,
    ) -> ProductResponse:

        product = (
            self.product_repo
            .get_by_product_code(
                product_code
            )
        )

        if product is None:

            raise ValueError(
                "Product not found."
            )

        return ProductResponse.model_validate(
            product
        )

    # =====================================================
    # Get All Products
    # =====================================================

    def get_all_products(
        self,
    ) -> List[ProductResponse]:

        products = (
            self.product_repo
            .get_all_products()
        )

        return [

            ProductResponse.model_validate(
                product
            )

            for product in products

        ]

    # =====================================================
    # Search Products
    # =====================================================

    def search(
        self,
        keyword: str,
    ) -> List[ProductResponse]:

        products = (
            self.product_repo.search(
                keyword
            )
        )

        return [

            ProductResponse.model_validate(
                product
            )

            for product in products

        ]
        # =====================================================
    # Update Product
    # =====================================================

    def update_product(
        self,
        product_id: int,
        product_data: ProductUpdate,
    ) -> ProductResponse:

        product = self.require_product(
            product_id
        )

        update_data = product_data.model_dump(
            exclude_unset=True
        )

        if (
            "category_id" in update_data
            and
            not self.product_repo.category_exists(
                update_data["category_id"]
            )
        ):

            raise ValueError(
                "Invalid Category."
            )

        if (
            "supplier_id" in update_data
            and
            not self.product_repo.supplier_exists(
                update_data["supplier_id"]
            )
        ):

            raise ValueError(
                "Invalid Supplier."
            )

        for field, value in update_data.items():

            setattr(
                product,
                field,
                value,
            )

        self.product_repo.update(
            product
        )

        self.commit()

        self.logger.info(
            "Product updated successfully ID=%s",
            product.id,
        )

        return ProductResponse.model_validate(
            product
        )

    # =====================================================
    # Delete Product
    # =====================================================

    def delete_product(
        self,
        product_id: int,
    ) -> bool:

        product = self.require_product(
            product_id
        )

        self.product_repo.delete(
            product
        )

        self.commit()

        self.logger.info(
            "Product deleted successfully ID=%s",
            product.id,
        )

        return True

    # =====================================================
    # Products By Category
    # =====================================================

    def products_by_category(
        self,
        category_id: int,
    ) -> List[ProductResponse]:

        products = (
            self.product_repo.by_category(
                category_id
            )
        )

        return [

            ProductResponse.model_validate(
                product
            )

            for product in products

        ]

    # =====================================================
    # Products By Supplier
    # =====================================================

    def products_by_supplier(
        self,
        supplier_id: int,
    ) -> List[ProductResponse]:

        products = (
            self.product_repo.by_supplier(
                supplier_id
            )
        )

        return [

            ProductResponse.model_validate(
                product
            )

            for product in products

        ]

    # =====================================================
    # Low Stock Products
    # =====================================================

    def low_stock_products(
        self,
        threshold: int = 10,
    ) -> List[ProductResponse]:

        products = (
            self.product_repo.low_stock_products(
                threshold
            )
        )

        return [

            ProductResponse.model_validate(
                product
            )

            for product in products

        ]

    # =====================================================
    # Out Of Stock Products
    # =====================================================

    def out_of_stock_products(
        self,
    ) -> List[ProductResponse]:

        products = (
            self.product_repo.out_of_stock_products()
        )

        return [

            ProductResponse.model_validate(
                product
            )

            for product in products

        ]

    # =====================================================
    # Dashboard Summary
    # =====================================================

    def dashboard_summary(
        self,
    ) -> dict:

        return (
            self.product_repo
            .dashboard_summary()
        )

    # =====================================================
    # Compatibility Wrappers
    # =====================================================

    def by_category(
        self,
        category_id: int,
    ):

        return self.products_by_category(
            category_id
        )

    def by_supplier(
        self,
        supplier_id: int,
    ):

        return self.products_by_supplier(
            supplier_id
        )
        # =====================================================
    # Statistics
    # =====================================================

    def total_products(
        self,
    ) -> int:
        """
        Total Products.
        """

        return (
            self.product_repo
            .total_products()
        )

    def products_per_category(
        self,
    ):
        """
        Products grouped by Category.
        """

        return (
            self.product_repo
            .products_per_category()
        )

    def products_per_supplier(
        self,
    ):
        """
        Products grouped by Supplier.
        """

        return (
            self.product_repo
            .products_per_supplier()
        )

    def inventory_value(
        self,
    ) -> float:
        """
        Total Inventory Value.
        """

        return (
            self.product_repo
            .inventory_value()
        )

    # =====================================================
    # Require Product
    # =====================================================

    def require_product(
        self,
        product_id: int,
    ) -> Product:
        """
        Retrieve Product or raise exception.
        """

        product = (
            self.product_repo
            .get_by_product_id(
                product_id
            )
        )

        if product is None:

            raise ValueError(
                f"Product {product_id} not found."
            )

        return product