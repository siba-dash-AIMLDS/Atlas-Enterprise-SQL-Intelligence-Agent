from app.database.session import SessionLocal

#from app.seed.seed_regions import seed_regions
from app.seed.seed_order_items import seed_order_items
session = SessionLocal()

try:
    #seed_regions(session)
    seed_order_items(session)
finally:
    session.close()