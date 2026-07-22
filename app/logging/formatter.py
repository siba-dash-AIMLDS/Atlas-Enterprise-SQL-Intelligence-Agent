"""
=========================================================
Enterprise AI Framework

Custom Log Formatter
=========================================================
"""

from __future__ import annotations

import logging


class AtlasFormatter(logging.Formatter):
    """
    Enterprise Log Formatter
    """

    default_format = (
        "%(asctime)s | "
        "%(levelname)-8s | "
        "%(name)-25s | "
        "%(filename)s:%(lineno)d | "
        "%(message)s"
    )

    default_datefmt = "%Y-%m-%d %H:%M:%S"

    def __init__(self):

        super().__init__(
            fmt=self.default_format,
            datefmt=self.default_datefmt,
        )