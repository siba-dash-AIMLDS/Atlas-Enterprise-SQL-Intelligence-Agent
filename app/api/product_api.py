"""
=========================================================
Enterprise AI Framework

Product REST API

Author : Siba Prasad Dash
Project : Atlas Enterprise SQL Intelligence Agent
=========================================================
"""

from __future__ import annotations

from typing import List

from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from sqlalchemy.orm import Session

from app.api.dependencies import get_db

from app.schemas.product_schema import (
    ProductCreate,
    ProductResponse,
    ProductUpdate,
)

from app.services.product_service import ProductService


router = APIRouter(

    prefix="/products",

    tags=["Products"],

)

# =========================================================
# Get All Products
# =========================================================

@router.get(
    "",
    response_model=List[ProductResponse],
)
def get_all_products(
    db: Session = Depends(get_db),
):

    service = ProductService(db)

    return service.get_all_products()


# =========================================================
# Get Product By ID
# =========================================================

@router.get(
    "/{product_id}",
    response_model=ProductResponse,
)
def get_product(
    product_id: int,
    db: Session = Depends(get_db),
):

    service = ProductService(db)

    product = service.get_product(product_id)

    if not product:

        raise HTTPException(

            status_code=404,

            detail="Product not found",

        )

    return product


# =========================================================
# Create Product
# =========================================================

@router.post(
    "",
    response_model=ProductResponse,
)
def create_product(
    product: ProductCreate,
    db: Session = Depends(get_db),
):

    service = ProductService(db)

    return service.create_product(product)


# =========================================================
# Update Product
# =========================================================

@router.put(
    "/{product_id}",
    response_model=ProductResponse,
)
def update_product(
    product_id: int,
    product: ProductUpdate,
    db: Session = Depends(get_db),
):

    service = ProductService(db)

    return service.update_product(
        product_id,
        product,
    )


# =========================================================
# Delete Product
# =========================================================

@router.delete(
    "/{product_id}",
)
def delete_product(
    product_id: int,
    db: Session = Depends(get_db),
):

    service = ProductService(db)

    service.delete_product(product_id)

    return {

        "message":
            "Product deleted successfully"

    }


# =========================================================
# Low Stock Products
# =========================================================

@router.get("/low-stock")
def low_stock(
    db: Session = Depends(get_db),
):

    service = ProductService(db)

    return service.low_stock_products()


# =========================================================
# Out Of Stock Products
# =========================================================

@router.get("/out-of-stock")
def out_of_stock(
    db: Session = Depends(get_db),
):

    service = ProductService(db)

    return service.out_of_stock_products()


# =========================================================
# Inventory Value
# =========================================================

@router.get("/inventory-value")
def inventory_value(
    db: Session = Depends(get_db),
):

    service = ProductService(db)

    return {

        "inventory_value":

            service.inventory_value()

    }


# =========================================================
# Dashboard
# =========================================================

@router.get("/dashboard")
def dashboard(
    db: Session = Depends(get_db),
):

    service = ProductService(db)

    return service.dashboard_summary()


# =========================================================
# Statistics
# =========================================================

@router.get("/statistics")
def statistics(
    db: Session = Depends(get_db),
):

    service = ProductService(db)

    return {

        "total_products":

            service.total_products(),

        "products_per_category":

            service.products_per_category(),

        "products_per_supplier":

            service.products_per_supplier(),

    }