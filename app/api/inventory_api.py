"""
=========================================================
Enterprise AI Framework

Inventory REST API

Author : Siba Prasad Dash
Project : Atlas Enterprise SQL Intelligence Agent

Description
-----------
REST API endpoints for Inventory Management.
=========================================================
"""

from __future__ import annotations

from typing import List

from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.api.dependencies import get_db

from app.schemas.inventory_schema import (
    InventoryCreate,
    InventoryUpdate,
    InventoryResponse,
)

from app.services.inventory_service import InventoryService


router = APIRouter(

    prefix="/inventory",

    tags=["Inventory"],

)

# =====================================================
# Dashboard
# =====================================================

@router.get("/dashboard")
def dashboard(
    db: Session = Depends(get_db),
):

    service = InventoryService(db)

    return service.dashboard_summary()


# =====================================================
# Statistics
# =====================================================

@router.get("/statistics")
def statistics(
    db: Session = Depends(get_db),
):

    service = InventoryService(db)

    return service.inventory_statistics()


# =====================================================
# Search Inventory
# =====================================================

@router.get("/search/{keyword}")
def search_inventory(
    keyword: str,
    db: Session = Depends(get_db),
):

    service = InventoryService(db)

    return service.search(keyword)


# =====================================================
# Low Stock
# =====================================================

@router.get("/low-stock")
def low_stock(
    db: Session = Depends(get_db),
):

    service = InventoryService(db)

    return service.low_stock_products()


# =====================================================
# Out Of Stock
# =====================================================

@router.get("/out-of-stock")
def out_of_stock(
    db: Session = Depends(get_db),
):

    service = InventoryService(db)

    return service.out_of_stock_products()


# =====================================================
# Reorder Products
# =====================================================

@router.get("/reorder")
def reorder_products(
    db: Session = Depends(get_db),
):

    service = InventoryService(db)

    return service.reorder_products()


# =====================================================
# Inventory By Product
# =====================================================

@router.get("/product/{product_id}")
def get_inventory_by_product(
    product_id: int,
    db: Session = Depends(get_db),
):

    service = InventoryService(db)

    return service.by_product(
        product_id
    )


# =====================================================
# Create Inventory
# =====================================================

@router.post(
    "/",
    response_model=InventoryResponse,
)
def create_inventory(
    inventory: InventoryCreate,
    db: Session = Depends(get_db),
):

    service = InventoryService(db)

    try:

        return service.create_inventory(
            inventory
        )

    except Exception as ex:

        raise HTTPException(

            status_code=400,

            detail=str(ex),

        )
    # =====================================================
# Get Inventory By ID
# =====================================================

@router.get(
    "/{inventory_id}",
    response_model=InventoryResponse,
)
def get_inventory(
    inventory_id: int,
    db: Session = Depends(get_db),
):

    service = InventoryService(db)

    try:

        return service.get_inventory(
            inventory_id
        )

    except Exception as ex:

        raise HTTPException(

            status_code=404,

            detail=str(ex),

        )


# =====================================================
# Get All Inventory
# =====================================================

@router.get(
    "/",
    response_model=List[InventoryResponse],
)
def get_all_inventory(
    db: Session = Depends(get_db),
):

    service = InventoryService(db)

    return service.get_all_inventory()


# =====================================================
# Update Inventory
# =====================================================

@router.put(
    "/{inventory_id}",
    response_model=InventoryResponse,
)
def update_inventory(
    inventory_id: int,
    inventory: InventoryUpdate,
    db: Session = Depends(get_db),
):

    service = InventoryService(db)

    try:

        return service.update_inventory(

            inventory_id,

            inventory,

        )

    except Exception as ex:

        raise HTTPException(

            status_code=400,

            detail=str(ex),

        )


# =====================================================
# Delete Inventory
# =====================================================

@router.delete(
    "/{inventory_id}",
)
def delete_inventory(
    inventory_id: int,
    db: Session = Depends(get_db),
):

    service = InventoryService(db)

    try:

        service.delete_inventory(
            inventory_id
        )

        return {

            "message":
                "Inventory deleted successfully."

        }

    except Exception as ex:

        raise HTTPException(

            status_code=400,

            detail=str(ex),

        )