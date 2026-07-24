"""
=========================================================
Reusable Charts
=========================================================
"""

import pandas as pd
import plotly.express as px
import streamlit as st


def bar_chart(
    data,
    x,
    y,
    title,
):

    if not data:

        st.info("No data available.")

        return

    df = pd.DataFrame(data)

    fig = px.bar(
        df,
        x=x,
        y=y,
        title=title,
    )

    st.plotly_chart(
        fig,
        use_container_width=True,
    )


def pie_chart(
    data,
    names,
    values,
    title,
):

    if not data:

        st.info("No data available.")

        return

    df = pd.DataFrame(data)

    fig = px.pie(
        df,
        names=names,
        values=values,
        title=title,
    )

    st.plotly_chart(
        fig,
        use_container_width=True,
    )


def line_chart(
    data,
    x,
    y,
    title,
):

    if not data:

        st.info("No data available.")

        return

    df = pd.DataFrame(data)

    fig = px.line(
        df,
        x=x,
        y=y,
        title=title,
    )

    st.plotly_chart(
        fig,
        use_container_width=True,
    )