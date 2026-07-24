"""
=========================================================
Atlas Enterprise SQL Intelligence Agent

Inventory
=========================================================
"""

import streamlit as st

from services.api_client import APIClient
from components.page_header import render_page_header
from components.forms import toolbar
from components.tables import render_searchable_table

api = APIClient()


def show_inventory():

    render_page_header(
        "Inventory",
        "Inventory Management",
    )

    actions = toolbar()

    try:

        inventory = api.get("inventory")

    except Exception as ex:

        st.error(ex)

        return

    render_searchable_table(
            inventory,
            actions["search"],
        )