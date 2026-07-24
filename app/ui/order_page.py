import streamlit as st


def show_order_page():

    st.title("Order Management")

    st.markdown("---")

    st.info(
        "Order operations will be connected to FastAPI."
    )