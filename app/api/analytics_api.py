"""
=========================================================
Enterprise AI Framework

Analytics REST API

Author : Siba Prasad Dash
Project : Atlas Enterprise SQL Intelligence Agent

Enterprise Dashboard & Business Intelligence APIs
=========================================================
"""

from __future__ import annotations

from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from app.api.dependencies import get_db
from app.services.analytics_service import AnalyticsService


router = APIRouter(

    prefix="/analytics",

    tags=["Analytics"],

)

# =====================================================
# Dashboard
# =====================================================

@router.get("/dashboard")
def dashboard(
    db: Session = Depends(get_db),
):

    service = AnalyticsService(db)

    return service.dashboard()


# =====================================================
# Executive Dashboard
# =====================================================

@router.get("/executive")
def executive_dashboard(
    db: Session = Depends(get_db),
):

    service = AnalyticsService(db)

    return service.executive_dashboard()


# =====================================================
# Enterprise KPIs
# =====================================================

@router.get("/kpis")
def enterprise_kpis(
    db: Session = Depends(get_db),
):

    service = AnalyticsService(db)

    return service.enterprise_kpis()


# =====================================================
# Sales Summary
# =====================================================

@router.get("/sales")
def sales_summary(
    db: Session = Depends(get_db),
):

    service = AnalyticsService(db)

    return service.sales_summary()


# =====================================================
# Analytics Summary
# =====================================================

@router.get("/summary")
def analytics_summary(
    db: Session = Depends(get_db),
):

    service = AnalyticsService(db)

    return service.analytics_summary()
# =====================================================
# Customer Analytics
# =====================================================

@router.get("/customers")
def customer_analytics(
    db: Session = Depends(get_db),
):

    service = AnalyticsService(db)

    return service.customer_analytics()


# =====================================================
# Employee Analytics
# =====================================================

@router.get("/employees")
def employee_analytics(
    db: Session = Depends(get_db),
):

    service = AnalyticsService(db)

    return service.employee_analytics()


# =====================================================
# Product Analytics
# =====================================================

@router.get("/products")
def product_analytics(
    db: Session = Depends(get_db),
):

    service = AnalyticsService(db)

    return service.product_analytics()


# =====================================================
# Inventory Analytics
# =====================================================

@router.get("/inventory")
def inventory_analytics(
    db: Session = Depends(get_db),
):

    service = AnalyticsService(db)

    return service.inventory_analytics()


# =====================================================
# Order Analytics
# =====================================================

@router.get("/orders")
def order_analytics(
    db: Session = Depends(get_db),
):

    service = AnalyticsService(db)

    return service.order_analytics()


# =====================================================
# Payment Analytics
# =====================================================

@router.get("/payments")
def payment_analytics(
    db: Session = Depends(get_db),
):

    service = AnalyticsService(db)

    return service.payment_analytics()


# =====================================================
# Repository Health
# =====================================================

@router.get("/health")
def health(
    db: Session = Depends(get_db),
):

    service = AnalyticsService(db)

    return service.health_check()