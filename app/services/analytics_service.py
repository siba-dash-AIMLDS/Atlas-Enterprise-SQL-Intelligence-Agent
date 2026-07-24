"""
=========================================================
Enterprise AI Framework

Analytics Service

Business Intelligence Layer

Author : Siba Prasad Dash
Project : Atlas Enterprise SQL Intelligence Agent
=========================================================
"""

from __future__ import annotations

from app.services.base_service import BaseService


class AnalyticsService(BaseService):
    """
    Enterprise Analytics Service
    """

    # =====================================================
    # Executive Dashboard
    # =====================================================

    def executive_dashboard(
        self,
    ) -> dict:

        return (

            self.analytics_repo

            .executive_dashboard()

        )

    # =====================================================
    # Enterprise KPIs
    # =====================================================

    def enterprise_kpis(
        self,
    ) -> dict:

        return (

            self.analytics_repo

            .enterprise_kpis()

        )

    # =====================================================
    # Sales Summary
    # =====================================================

    def sales_summary(
        self,
    ) -> dict:

        return (

            self.analytics_repo

            .sales_summary()

        )

    # =====================================================
    # Complete Dashboard
    # =====================================================

    def dashboard(
        self,
    ) -> dict:

        return (

            self.analytics_repo

            .complete_dashboard()

        )
        # =====================================================
    # Customer Analytics
    # =====================================================

    def customer_analytics(
        self,
    ) -> dict:

        return {

            "top_customers":
                self.analytics_repo.top_customers(),

        }

    # =====================================================
    # Employee Analytics
    # =====================================================

    def employee_analytics(
        self,
    ) -> dict:

        return {

            "top_employees":
                self.analytics_repo.top_employees(),

        }

    # =====================================================
    # Product Analytics
    # =====================================================

    def product_analytics(
        self,
    ) -> dict:

        return {

            "top_products":
                self.analytics_repo.top_products(),

            "sales_by_category":
                self.analytics_repo.sales_by_category(),

            "sales_by_supplier":
                self.analytics_repo.sales_by_supplier(),

        }

    # =====================================================
    # Inventory Analytics
    # =====================================================

    def inventory_analytics(
        self,
    ) -> dict:

        return {

            "inventory_value":
                self.analytics_repo.inventory_value(),

            "low_stock":
                self.analytics_repo.low_stock_products(),

            "out_of_stock":
                self.analytics_repo.out_of_stock_products(),

        }

    # =====================================================
    # Order Analytics
    # =====================================================

    def order_analytics(
        self,
    ) -> dict:

        return {

            "sales_summary":
                self.analytics_repo.sales_summary(),

            "sales_by_region":
                self.analytics_repo.sales_by_region(),

        }

    # =====================================================
    # Payment Analytics
    # =====================================================

    def payment_analytics(
        self,
    ) -> dict:

        return {

            "payment_summary":
                self.analytics_repo.payment_summary(),

            "payment_method_summary":
                self.analytics_repo.payment_method_summary(),

        }
        # =====================================================
    # Analytics Summary
    # =====================================================

    def analytics_summary(
        self,
    ) -> dict:
        """
        Complete Enterprise Analytics Summary.
        """

        return {

            "sales":
                self.sales_summary(),

            "customers":
                self.customer_analytics(),

            "employees":
                self.employee_analytics(),

            "products":
                self.product_analytics(),

            "orders":
                self.order_analytics(),

            "payments":
                self.payment_analytics(),

            "inventory":
                self.inventory_analytics(),

        }

    # =====================================================
    # Repository Health
    # =====================================================

    def repository_health(
        self,
    ) -> dict:
        """
        Analytics Repository Health.
        """

        return (
            self.analytics_repo
            .repository_health()
        )

    # =====================================================
    # Health Check
    # =====================================================

    def health_check(
        self,
    ) -> dict:
        """
        Analytics Health Check.
        """

        return {

            "service":
                "AnalyticsService",

            "status":
                "Healthy",

            "repository":
                self.repository_health(),

        }

    # =====================================================
    # Audit
    # =====================================================

    def audit(
        self,
    ) -> None:
        """
        Audit Analytics Execution.
        """

        self.info(

            "Enterprise Analytics Dashboard Generated."

        )

        self.info(

            "Executive KPIs Generated."

        )

        self.info(

            "Analytics Repository Healthy."

        )