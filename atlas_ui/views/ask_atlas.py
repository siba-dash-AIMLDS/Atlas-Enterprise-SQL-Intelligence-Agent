"""
=========================================================
Atlas Enterprise SQL Intelligence Agent

Ask Atlas

Sprint 9 Placeholder
=========================================================
"""

import streamlit as st

from components.page_header import render_page_header


def show_ask_atlas():

    render_page_header(

        "Ask Atlas",

        "Enterprise AI Assistant",

    )

    question = st.text_area(

        "Ask a business question",

        placeholder="Example: Show top customers",

    )

    if st.button(

        "Ask Atlas",

        use_container_width=True,

    ):

        st.info(

            "AI Layer will be enabled in Sprint 9."

        )

    st.divider()

    st.subheader("Coming in Sprint 9")

    st.markdown("""

- Natural Language Chat

- SQL Generation

- RAG

- Document Intelligence

- LangChain

- LangGraph

- MCP Server

""")