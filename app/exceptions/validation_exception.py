"""
Business Validation Exceptions
"""

from .base_exception import AtlasException


class BusinessValidationException(
    AtlasException
):
    """
    Business Rule Validation Failed
    """

    pass