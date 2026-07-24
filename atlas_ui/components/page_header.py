"""
=========================================================
Reusable Page Header
=========================================================
"""

import streamlit as st


def render_page_header(
    title: str,
    subtitle: str,
):

    st.title(title)

    st.caption(subtitle)

    st.divider()