"""
=========================================================
Atlas Enterprise SQL Intelligence Agent

Products
=========================================================
"""

import streamlit as st

from services.api_client import APIClient
from components.page_header import render_page_header
from components.forms import toolbar
from components.tables import render_searchable_table

api = APIClient()


def show_products():

    render_page_header(
        "Products",
        "Product Management",
    )

    actions = toolbar()

    try:

        products = api.get("products")

    except Exception as ex:

        st.error(ex)

        return

    render_searchable_table(
        products,
        actions["search"],
        )