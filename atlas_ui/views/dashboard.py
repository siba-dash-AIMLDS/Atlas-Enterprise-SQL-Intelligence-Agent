"""
=========================================================
Atlas Enterprise SQL Intelligence Agent

Dashboard
=========================================================
"""

from services.api_client import APIClient

from components.page_header import render_page_header
from components.cards import metric_card
from components.charts import (
    bar_chart,
    pie_chart,
)

import streamlit as st


api = APIClient()


def show_dashboard():

    render_page_header(
        "Dashboard",
        "Enterprise Executive Dashboard",
    )

    try:

        dashboard = api.get(
            "analytics/dashboard"
        )

    except Exception as ex:

        st.error(ex)

        return

    # =====================================================
    # Executive Dashboard
    # =====================================================

    executive = dashboard.get(
        "executive",
        {},
    )

    # =====================================================
    # Sales Summary
    # =====================================================

    sales = executive.get(
        "sales_summary",
        {},
    )

    # =====================================================
    # Enterprise KPIs
    # =====================================================

    kpi = executive.get(
        "enterprise_kpis",
        {},
    )

    # =====================================================
    # KPI Cards
    # =====================================================

    col1, col2, col3, col4 = st.columns(4)

    with col1:

        metric_card(
            "Customers",
            kpi.get(
                "customers",
                0,
            ),
        )

    with col2:

        metric_card(
            "Orders",
            kpi.get(
                "orders",
                0,
            ),
        )

    with col3:

        metric_card(
            "Products",
            kpi.get(
                "products",
                0,
            ),
        )

    with col4:

        metric_card(
            "Revenue",
            sales.get(
                "total_sales",
                0,
            ),
        )

    # =====================================================
    # Top Products
    # =====================================================

    st.subheader(
        "Top Products"
    )

    bar_chart(

        executive.get(
            "top_products",
            [],
        ),

        x="product_name",

        y="revenue",

        title="Top Products",

    )

    # =====================================================
    # Payment Summary
    # =====================================================

    st.subheader(
        "Payment Summary"
    )

    pie_chart(

        executive.get(
            "payment_summary",
            [],
        ),

        names="payment_status",

        values="amount",

        title="Payment Status",

    )

    # =====================================================
    # Debug (Temporary)
    # Remove after Sprint 8 Validation
    # =====================================================

    # st.json(dashboard)