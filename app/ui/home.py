import streamlit as st


def show_home():

    st.title("Atlas Enterprise SQL Intelligence Agent")

    st.markdown("---")

    st.subheader("Enterprise SQL Intelligence Platform")

    col1, col2, col3 = st.columns(3)

    col1.metric("Customers", "--")

    col2.metric("Orders", "--")

    col3.metric("Revenue", "--")

    st.info(
        "Select a module from the left navigation."
    )