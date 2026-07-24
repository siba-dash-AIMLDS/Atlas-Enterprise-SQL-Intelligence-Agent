"""
=========================================================
Atlas Enterprise SQL Intelligence Agent

Orders
=========================================================
"""

import streamlit as st

from services.api_client import APIClient
from components.page_header import render_page_header
from components.forms import toolbar
from components.tables import render_searchable_table

api = APIClient()


def show_orders():

    render_page_header(
        "Orders",
        "Order Management",
    )

    actions = toolbar()

    try:

        orders = api.get("orders")

    except Exception as ex:

        st.error(ex)

        return

    render_searchable_table(
            orders,
            actions["search"],
            )