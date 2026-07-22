"""
Seed Customers
"""

import random

from faker import Faker

from sqlalchemy.orm import Session

from app.models.customer import Customer
from app.models.region import Region


fake = Faker()


def seed_customers(session: Session):

    if session.query(Customer).count() > 0:
        print("Customers already exist.")
        return

    regions = session.query(Region).all()

    for i in range(500):

        customer = Customer(

            customer_code=f"CUST{i+1:05}",

            first_name=fake.first_name(),

            last_name=fake.last_name(),

            email=fake.unique.email(),

            phone=fake.phone_number(),

            address=fake.street_address(),

            city=fake.city(),

            state=fake.state(),

            country=fake.country(),

            postal_code=fake.postcode(),

            region_id=random.choice(regions).id,

        )

        session.add(customer)

    session.commit()

    print("500 Customers Inserted")