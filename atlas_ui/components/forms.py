"""
=========================================================
Reusable Forms
=========================================================
"""

import streamlit as st


def toolbar():

    col1, col2, col3, col4 = st.columns(4)

    with col1:

        refresh = st.button(
            "🔄 Refresh",
            use_container_width=True,
        )

    with col2:

        add = st.button(
            "➕ Add",
            use_container_width=True,
        )

    with col3:

        export = st.button(
            "📥 Export",
            use_container_width=True,
        )

    with col4:

        search = st.text_input(
        "Search",
        key="toolbar_search",
        )

    return {

        "refresh": refresh,

        "add": add,

        "export": export,

        "search": search,

    }


def confirm_delete():

    return st.checkbox(
        "Confirm Delete"
    )


def save_cancel_buttons():

    col1, col2 = st.columns(2)

    with col1:

        save = st.form_submit_button(
            "💾 Save",
            use_container_width=True,
        )

    with col2:

        cancel = st.form_submit_button(
            "❌ Cancel",
            use_container_width=True,
        )

    return save, cancel