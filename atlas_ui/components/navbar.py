"""
=========================================================
Enterprise Navigation Bar
=========================================================
"""

from datetime import datetime

import streamlit as st


def render_navbar(page):

    col1, col2 = st.columns([4, 1])

    with col1:

        st.markdown(
            f"### {page}"
        )

    with col2:

        st.caption(

            datetime.now().strftime(
                "%d %b %Y"
            )

        )

    st.divider()