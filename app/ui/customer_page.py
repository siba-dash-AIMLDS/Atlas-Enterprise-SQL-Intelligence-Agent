import streamlit as st


def show_customer_page():

    st.title("Customer Management")

    st.markdown("---")

    st.info(
        "Customer operations will be connected to FastAPI."
    )