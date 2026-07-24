import streamlit as st


def show_payment_page():

    st.title("Payment Management")

    st.markdown("---")

    st.info(
        "Payment operations will be connected to FastAPI."
    )