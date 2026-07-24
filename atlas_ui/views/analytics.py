"""
=========================================================
Atlas Enterprise SQL Intelligence Agent

Analytics
=========================================================
"""

import streamlit as st

from services.api_client import APIClient

from components.page_header import render_page_header
from components.charts import (
    bar_chart,
    pie_chart,
)
from components.tables import render_table

api = APIClient()


def show_analytics():

    render_page_header(
        "Analytics",
        "Enterprise Business Intelligence",
    )

    try:

        summary = api.get("analytics/summary")

    except Exception as ex:

        st.error(ex)

        return

    st.subheader("Top Customers")

    render_table(
        summary["customers"]["top_customers"]
    )

    st.subheader("Top Products")

    bar_chart(

        summary["products"]["top_products"],

        x="product_name",

        y="revenue",

        title="Top Products",

    )

    st.subheader("Payment Summary")

    pie_chart(

        summary["payments"]["payment_summary"],

        names="payment_status",

        values="amount",

        title="Payments",

    )