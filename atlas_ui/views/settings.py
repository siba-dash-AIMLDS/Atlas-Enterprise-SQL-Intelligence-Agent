"""
=========================================================
Atlas Enterprise SQL Intelligence Agent

Settings
=========================================================
"""

import streamlit as st

from config.settings import (
    VERSION,
    ENVIRONMENT,
    API_BASE_URL,
)

from components.page_header import render_page_header


def show_settings():

    render_page_header(

        "Settings",

        "Application Configuration",

    )

    st.subheader("Application")

    st.write(f"Version : {VERSION}")

    st.write(f"Environment : {ENVIRONMENT}")

    st.write(f"Backend : {API_BASE_URL}")

    st.divider()

    st.subheader("Future Features")

    st.markdown("""

- Azure AD Authentication

- Theme Customization

- User Preferences

- AI Configuration

- LLM Selection

- Prompt Settings

- RAG Settings

- MCP Settings

""")