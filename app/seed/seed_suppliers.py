"""
Seed Suppliers
"""

from faker import Faker
from sqlalchemy.orm import Session

from app.models.supplier import Supplier

fake = Faker()


def seed_suppliers(session: Session):

    if session.query(Supplier).count() > 0:
        print("Suppliers already exist.")
        return

    suppliers = []

    for _ in range(25):

        suppliers.append(

            Supplier(

                supplier_name=fake.company(),

                contact_name=fake.name(),

                email=fake.unique.company_email(),

                phone=fake.phone_number(),

                city=fake.city(),

                country=fake.country(),

            )

        )

    session.add_all(suppliers)

    session.commit()

    print("25 Suppliers Inserted")