"""
=========================================================
Enterprise AI Framework

Logging Decorators
=========================================================
"""

from __future__ import annotations

import functools
import time

from .logger import get_logger

logger = get_logger(__name__)


def log_execution(func):
    """
    Logs execution time of a function.
    """

    @functools.wraps(func)
    def wrapper(*args, **kwargs):

        start = time.perf_counter()

        logger.info(
            "Started : %s",
            func.__qualname__,
        )

        try:

            result = func(
                *args,
                **kwargs,
            )

            elapsed = (
                time.perf_counter()
                - start
            )

            logger.info(
                "Completed : %s (%.4f sec)",
                func.__qualname__,
                elapsed,
            )

            return result

        except Exception:

            logger.exception(
                "Failed : %s",
                func.__qualname__,
            )

            raise

    return wrapper