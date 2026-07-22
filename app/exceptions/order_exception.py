"""
Order Exceptions
"""

from .base_exception import AtlasException


class OrderNotFoundException(
    AtlasException
):
    pass


class InvalidOrderException(
    AtlasException
):
    pass