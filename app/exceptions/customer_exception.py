"""
Customer Exceptions
"""

from .base_exception import AtlasException


class CustomerNotFoundException(
    AtlasException
):
    pass


class CustomerAlreadyExistsException(
    AtlasException
):
    pass