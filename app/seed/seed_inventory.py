"""
Seed Inventory
"""

import random
from datetime import datetime, timedelta

from sqlalchemy.orm import Session

from app.models.inventory import Inventory
from app.models.product import Product


def seed_inventory(session: Session):

    if session.query(Inventory).count() > 0:
        print("Inventory already exists.")
        return

    products = session.query(Product).all()

    for product in products:

        inventory = Inventory(

            product_id=product.id,

            quantity_in_stock=random.randint(50, 500),

            reorder_level=random.randint(10, 40),

            maximum_stock=random.randint(500, 1000),

            last_restocked=datetime.now()
            - timedelta(days=random.randint(1, 60))

        )

        session.add(inventory)

    session.commit()

    print("Inventory Created")