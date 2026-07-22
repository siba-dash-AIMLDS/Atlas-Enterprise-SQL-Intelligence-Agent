"""
Inventory Exceptions
"""

from .base_exception import AtlasException


class InventoryNotFoundException(
    AtlasException
):
    pass


class InsufficientInventoryException(
    AtlasException
):
    pass