"""
=========================================================
Enterprise AI Framework

Atlas Enterprise SQL Intelligence Agent

Streamlit Main Application

Author : Siba Prasad Dash
=========================================================
"""

import streamlit as st

from app.ui.home import show_home
from app.ui.customer_page import show_customer_page
from app.ui.employee_page import show_employee_page
from app.ui.product_page import show_product_page
from app.ui.inventory_page import show_inventory_page
from app.ui.order_page import show_order_page
from app.ui.payment_page import show_payment_page
from app.ui.analytics_page import show_analytics_page
from app.ui.settings import show_settings

st.set_page_config(
    page_title="Atlas Enterprise SQL Intelligence Agent",
    page_icon="🤖",
    layout="wide",
)

st.sidebar.title("Atlas")

page = st.sidebar.radio(
    "Navigation",
    (
        "Home",
        "Customers",
        "Employees",
        "Products",
        "Inventory",
        "Orders",
        "Payments",
        "Analytics",
        "Settings",
    ),
)

if page == "Home":
    show_home()

elif page == "Customers":
    show_customer_page()

elif page == "Employees":
    show_employee_page()

elif page == "Products":
    show_product_page()

elif page == "Inventory":
    show_inventory_page()

elif page == "Orders":
    show_order_page()

elif page == "Payments":
    show_payment_page()

elif page == "Analytics":
    show_analytics_page()

else:
    show_settings()