"""
Application Cache
"""

import streamlit as st


class CacheService:

    @staticmethod

    def clear():

        st.cache_data.clear()

    @staticmethod

    def clear_resource():

        st.cache_resource.clear()