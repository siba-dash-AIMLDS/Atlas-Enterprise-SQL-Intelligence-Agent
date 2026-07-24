"""
=========================================================
Atlas Enterprise SQL Intelligence Agent

Reusable KPI Cards
=========================================================
"""

import streamlit as st


def metric_card(
    title: str,
    value,
    delta: str = "",
):

    st.metric(
        label=title,
        value=value,
        delta=delta,
    )


def info_card(
    title: str,
    value,
):

    with st.container(border=True):

        st.subheader(title)

        st.write(value)


def status_card(
    title: str,
    status: str,
):

    with st.container(border=True):

        st.subheader(title)

        if status.lower() == "healthy":
            st.success(status)

        elif status.lower() == "warning":
            st.warning(status)

        else:
            st.error(status)