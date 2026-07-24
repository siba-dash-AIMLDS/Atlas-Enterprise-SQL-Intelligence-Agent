"""
=========================================================
Atlas Enterprise SQL Intelligence Agent

Payments
=========================================================
"""

import streamlit as st

from services.api_client import APIClient
from components.page_header import render_page_header
from components.forms import toolbar
from components.tables import render_searchable_table

api = APIClient()


def show_payments():

    render_page_header(
        "Payments",
        "Payment Management",
    )

    actions = toolbar()

    try:

        payments = api.get("payments")

    except Exception as ex:

        st.error(ex)

        return

    render_searchable_table(
                payments,
                actions["search"],
                )