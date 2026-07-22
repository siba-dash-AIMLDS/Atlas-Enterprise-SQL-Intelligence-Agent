"""
Seed Products
"""

import random
from decimal import Decimal

from faker import Faker
from sqlalchemy.orm import Session

from app.models.category import Category
from app.models.product import Product
from app.models.supplier import Supplier

fake = Faker()


def seed_products(session: Session):

    if session.query(Product).count() > 0:
        print("Products already exist.")
        return

    categories = session.query(Category).all()
    suppliers = session.query(Supplier).all()

    for i in range(100):

        cost = round(random.uniform(100, 5000), 2)

        selling = round(cost * random.uniform(1.15, 1.60), 2)

        product = Product(

            product_code=f"PRD{i+1:04}",

            product_name=fake.word().title() + " Device",

            description=fake.sentence(),

            cost_price=Decimal(str(cost)),

            unit_price=Decimal(str(selling)),

            category_id=random.choice(categories).id,

            supplier_id=random.choice(suppliers).id,

        )

        session.add(product)

    session.commit()

    print("100 Products Inserted")