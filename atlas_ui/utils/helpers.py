"""
Common Helper Functions
"""
import streamlit as st
from pathlib import Path

def show_success(message):

    st.success(message)


def show_error(message):

    st.error(message)


def show_warning(message):

    st.warning(message)


def show_info(message):

    st.info(message)



def get_asset_path(filename: str) -> str:
    return str(
        Path(__file__).parent.parent
        / "assets"
        / filename
    )