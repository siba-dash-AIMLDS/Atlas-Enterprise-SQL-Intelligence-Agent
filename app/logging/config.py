"""
=========================================================
Enterprise AI Framework

Logging Configuration
=========================================================
"""

from pathlib import Path

LOG_LEVEL = "INFO"

LOG_DIRECTORY = Path("logs")

LOG_DIRECTORY.mkdir(
    exist_ok=True,
)

LOG_FILE = LOG_DIRECTORY / "atlas.log"

MAX_LOG_SIZE = 10 * 1024 * 1024

BACKUP_COUNT = 5