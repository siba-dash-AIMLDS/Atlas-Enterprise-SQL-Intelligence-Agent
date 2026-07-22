from app.database.base import Base
from app.database.connection import engine

from app.models import *

print("Dropping tables...")
Base.metadata.drop_all(bind=engine)

print("Creating tables...")
Base.metadata.create_all(bind=engine)

print("Database reset completed.")