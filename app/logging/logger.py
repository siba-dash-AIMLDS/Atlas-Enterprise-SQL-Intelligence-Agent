"""
=========================================================
Enterprise AI Framework

Logger Factory
=========================================================
"""

from __future__ import annotations

import logging

from logging.handlers import RotatingFileHandler

from .config import (
    BACKUP_COUNT,
    LOG_FILE,
    LOG_LEVEL,
    MAX_LOG_SIZE,
)

from .formatter import AtlasFormatter


def get_logger(
    name: str,
) -> logging.Logger:
    """
    Returns a configured logger.
    """

    logger = logging.getLogger(name)

    if logger.handlers:
        return logger

    logger.setLevel(LOG_LEVEL)

    formatter = AtlasFormatter()

    console_handler = logging.StreamHandler()

    console_handler.setFormatter(
        formatter,
    )

    file_handler = RotatingFileHandler(
        LOG_FILE,
        maxBytes=MAX_LOG_SIZE,
        backupCount=BACKUP_COUNT,
        encoding="utf-8",
    )

    file_handler.setFormatter(
        formatter,
    )

    logger.addHandler(console_handler)

    logger.addHandler(file_handler)

    logger.propagate = False

    return logger