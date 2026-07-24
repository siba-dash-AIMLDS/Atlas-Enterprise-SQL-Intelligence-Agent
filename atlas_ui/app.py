"""
=========================================================
Atlas Enterprise SQL Intelligence Agent

Streamlit Application

Author : Siba Prasad Dash
=========================================================
"""

import streamlit as st

from config.settings import (
    APP_TITLE,
    PAGE_ICON,
    LAYOUT,
    SIDEBAR_STATE,
)

from components.sidebar import render_sidebar
from components.navbar import render_navbar

from views.dashboard import show_dashboard
from views.customers import show_customers


from views.employees import show_employees
from views.products import show_products
from views.inventory import show_inventory
from views.orders import show_orders
from views.payments import show_payments
from views.analytics import show_analytics
from views.ask_atlas import show_ask_atlas
from views.settings import show_settings


st.set_page_config(
    page_title=APP_TITLE,
    page_icon=PAGE_ICON,
    layout=LAYOUT,
    initial_sidebar_state=SIDEBAR_STATE,
)

# ---------------------------------------------
# Sidebar
# ---------------------------------------------

selected_page = render_sidebar()

# ---------------------------------------------
# Navigation Bar
# ---------------------------------------------

render_navbar(selected_page)

# ---------------------------------------------
# Page Router
# ---------------------------------------------

PAGE_ROUTES = {

    "Dashboard": show_dashboard,

    "Customers": show_customers,

    "Employees": show_employees,

    "Products": show_products,

    "Inventory": show_inventory,

    "Orders": show_orders,

    "Payments": show_payments,

    "Analytics": show_analytics,

    "Ask Atlas": show_ask_atlas,

    "Settings": show_settings,

}

PAGE_ROUTES[selected_page]()

# ---------------------------------------------
# Footer
# ---------------------------------------------

st.divider()

st.caption(
    "Atlas Enterprise SQL Intelligence Agent | Version 1.0"
)