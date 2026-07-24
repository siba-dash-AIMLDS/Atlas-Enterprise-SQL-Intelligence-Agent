"""
Formatting Utilities
"""

from config.constants import CURRENCY


def currency(value):

    return f"{CURRENCY}{value:,.2f}"


def percentage(value):

    return f"{value:.2f} %"


def integer(value):

    return f"{value:,}"