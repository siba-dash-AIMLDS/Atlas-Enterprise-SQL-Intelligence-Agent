import streamlit as st


def show_inventory_page():

    st.title("Inventory Management")

    st.markdown("---")

    st.info(
        "Inventory operations will be connected to FastAPI."
    )