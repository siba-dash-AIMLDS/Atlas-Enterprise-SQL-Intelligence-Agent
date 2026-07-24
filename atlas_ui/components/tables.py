"""
=========================================================
Reusable Data Tables
=========================================================
"""

import pandas as pd
import streamlit as st


def render_table(data):

    if not data:

        st.info("No records found.")

        return

    df = pd.DataFrame(data)

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True,
    )


def render_searchable_table(data):

    """
=========================================================
Reusable Searchable Tables
=========================================================
"""

import pandas as pd
import streamlit as st


def render_searchable_table(
    data,
    search_text: str = "",
):

    if not data:
        st.info("No records found.")
        return

    df = pd.DataFrame(data)

    if search_text:

        df = df.astype(str)

        mask = df.apply(
            lambda row: row.str.contains(
                search_text,
                case=False,
                na=False
            ).any(),
            axis=1,
        )

        df = df[mask]

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True,
    )