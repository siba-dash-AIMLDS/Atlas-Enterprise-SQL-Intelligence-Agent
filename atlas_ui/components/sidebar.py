"""
=========================================================
Atlas Enterprise SQL Intelligence Agent

Enterprise Sidebar

Author : Siba Prasad Dash
=========================================================
"""

from pathlib import Path

import streamlit as st
from streamlit_option_menu import option_menu
from utils.helpers import get_asset_path

from config.constants import MENU_ITEMS
from config.settings import VERSION, ENVIRONMENT


def render_sidebar():
    """
    Render Enterprise Sidebar
    """

    with st.sidebar:

        # --------------------------------------------------
        # Logo
        # --------------------------------------------------

        # Logo will be added after Sprint 8 validation.

        # --------------------------------------------------
        # Application Title
        # --------------------------------------------------

        st.title("ATLAS")

        st.caption("Enterprise SQL Intelligence Agent")

        st.divider()

        # --------------------------------------------------
        # Navigation
        # --------------------------------------------------

        selected = option_menu(
            menu_title=None,
            options=MENU_ITEMS,
            icons=[
                "speedometer2",
                "people",
                "person-badge",
                "box",
                "boxes",
                "cart",
                "credit-card",
                "graph-up",
                "robot",
                "gear",
            ],
            menu_icon="cast",
            default_index=0,
            orientation="vertical",
        )

        st.divider()

        # --------------------------------------------------
        # Application Information
        # --------------------------------------------------

        st.caption(f"**Version :** {VERSION}")
        st.caption(f"**Environment :** {ENVIRONMENT}")
        st.caption("**User :** Administrator")

        st.divider()

        st.success("🟢 Backend Connected")

    return selected