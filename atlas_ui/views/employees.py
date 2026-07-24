"""
=========================================================
Employees
=========================================================
"""

import streamlit as st

from services.api_client import APIClient

from components.page_header import render_page_header
from components.forms import toolbar
from components.tables import render_searchable_table

api = APIClient()


def show_employees():

    render_page_header(

        "Employees",

        "Employee Management",

    )

    actions = toolbar()

    try:

        employees = api.get(
            "employees"
        )

    except Exception as ex:

        st.error(ex)

        return

    render_searchable_table(
        employees,
        actions["search"],
    )