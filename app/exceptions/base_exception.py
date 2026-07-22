"""
=========================================================
Enterprise AI Framework

Base Exception

Author : Siba Prasad Dash
=========================================================
"""


class AtlasException(Exception):
    """
    Base Exception

    Every custom exception inherits from this class.
    """

    def __init__(
        self,
        message: str,
    ):

        self.message = message

        super().__init__(message)

    def __str__(self):

        return self.message