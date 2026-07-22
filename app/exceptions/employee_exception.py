"""
Employee Exceptions
"""

from .base_exception import AtlasException


class EmployeeNotFoundException(
    AtlasException
):
    pass


class EmployeeAlreadyExistsException(
    AtlasException
):
    pass