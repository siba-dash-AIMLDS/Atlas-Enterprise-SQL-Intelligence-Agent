"""
=========================================================
Customers
=========================================================
"""

import streamlit as st

from services.api_client import APIClient

from components.page_header import render_page_header
from components.forms import toolbar
from components.tables import render_searchable_table

api = APIClient()


def show_customers():

    render_page_header(

        "Customers",

        "Customer Management",

    )

    actions = toolbar()

    try:

        customers = api.get(
            "customers"
        )

    except Exception as ex:

        st.error(ex)

        return

    render_searchable_table(
        customers,
        actions["search"],
    )