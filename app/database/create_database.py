"""
Creates the complete Atlas Database
"""

from app.database.base import Base
from app.database.connection import engine

# Import ALL models

from app.models import *

Base.metadata.create_all(bind=engine)

print("=" * 60)
print("Atlas Enterprise Database Created Successfullyy")
print("=" * 60)