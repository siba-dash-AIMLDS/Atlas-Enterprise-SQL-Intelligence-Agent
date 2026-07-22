"""
=========================================================
Enterprise AI Framework

Product Service

Business logic layer for Product operations.

Author : Siba Prasad Dash
Version : 1.0
=========================================================
"""

from __future__ import annotations

from decimal import Decimal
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
            "Creating Product %s",
            product_data.product_code,
        )

        if self.uow.product.product_exists(
            product_data.product_code
        ):
            raise ValueError(
                "Product code already exists."
            )

        if product_data.unit_price <= Decimal("0"):
            raise ValueError(
                "Unit price must be greater than zero."
            )

        if product_data.cost_price < Decimal("0"):
            raise ValueError(
                "Cost price cannot be negative."
            )

        product = Product(
            **product_data.model_dump()
        )

        self.uow.product.add(product)

        self.uow.commit()

        self.logger.info(
            "Product created successfully ID=%s",
            product.id,
        )

        return ProductResponse.model_validate(product)

    # =====================================================
    # Get Product
    # =====================================================

    def get_product(
        self,
        product_id: int,
    ) -> ProductResponse:

        product = self.uow.product.get_by_product_id(
            product_id
        )

        if product is None:
            raise ValueError("Product not found.")

        return ProductResponse.model_validate(product)

    # =====================================================
    # Get Product By Code
    # =====================================================

    def get_product_by_code(
        self,
        product_code: str,
    ) -> ProductResponse:

        product = self.uow.product.get_by_product_code(
            product_code
        )

        if product is None:
            raise ValueError("Product not found.")

        return ProductResponse.model_validate(product)

    # =====================================================
    # Get All Products
    # =====================================================

    def get_all_products(
        self,
    ) -> List[ProductResponse]:

        products = self.uow.product.get_all_products()

        return [
            ProductResponse.model_validate(product)
            for product in products
        ]

    # =====================================================
    # Search
    # =====================================================

    def search_products(
        self,
        keyword: str,
    ) -> List[ProductResponse]:

        products = self.uow.product.search(keyword)

        return [
            ProductResponse.model_validate(product)
            for product in products
        ]

    # =====================================================
    # Category Filter
    # =====================================================

    def products_by_category(
        self,
        category_id: int,
    ) -> List[ProductResponse]:

        products = self.uow.product.by_category(
            category_id
        )

        return [
            ProductResponse.model_validate(product)
            for product in products
        ]

    # =====================================================
    # Supplier Filter
    # =====================================================

    def products_by_supplier(
        self,
        supplier_id: int,
    ) -> List[ProductResponse]:

        products = self.uow.product.by_supplier(
            supplier_id
        )

        return [
            ProductResponse.model_validate(product)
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

        product = self.uow.product.get_by_product_id(
            product_id
        )

        if product is None:
            raise ValueError("Product not found.")

        update_data = product_data.model_dump(
            exclude_unset=True
        )

        if (
            "unit_price" in update_data
            and update_data["unit_price"] <= Decimal("0")
        ):
            raise ValueError(
                "Unit price must be greater than zero."
            )

        if (
            "cost_price" in update_data
            and update_data["cost_price"] < Decimal("0")
        ):
            raise ValueError(
                "Cost price cannot be negative."
            )

        for field, value in update_data.items():
            setattr(product, field, value)

        self.uow.product.update(product)

        self.uow.commit()

        return ProductResponse.model_validate(product)

    # =====================================================
    # Delete Product
    # =====================================================

    def delete_product(
        self,
        product_id: int,
    ) -> bool:

        product = self.uow.product.get_by_product_id(
            product_id
        )

        if product is None:
            return False

        self.uow.product.delete(product)

        self.uow.commit()

        return True

    # =====================================================
    # Inventory
    # =====================================================

    def low_stock_products(self):

        return self.uow.product.low_stock_products()

    def out_of_stock_products(self):

        return self.uow.product.out_of_stock_products()

    def inventory_value(self):

        return self.uow.product.inventory_value()

    # =====================================================
    # Dashboard
    # =====================================================

    def product_dashboard(
        self,
    ) -> dict:

        return self.uow.product.dashboard_summary()