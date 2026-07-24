"""
=========================================================
Enterprise AI Framework

FastAPI Dependencies

Provides dependency injection for:

• Database Session
• Services
• Authentication (Future)

Author : Siba Prasad Dash
=========================================================
"""

from collections.abc import Generator

from sqlalchemy.orm import Session

from app.database.session import SessionLocal


def get_db() -> Generator[Session, None, None]:
    """
    Database Dependency
    """

    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()