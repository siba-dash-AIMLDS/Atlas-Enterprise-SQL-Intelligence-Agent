"""
Repository Exceptions
"""

from .base_exception import AtlasException


class RepositoryException(
    AtlasException
):
    """
    Generic Repository Exception
    """

    pass


class DatabaseException(
    RepositoryException
):
    """
    Database Operation Failed
    """

    pass