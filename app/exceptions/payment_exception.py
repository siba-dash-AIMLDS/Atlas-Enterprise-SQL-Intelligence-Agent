"""
Payment Exceptions
"""

from .base_exception import AtlasException


class PaymentNotFoundException(
    AtlasException
):
    pass


class PaymentFailedException(
    AtlasException
):
    pass