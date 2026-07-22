"""
Seed Orders
"""

import random
from decimal import Decimal

from faker import Faker
from sqlalchemy.orm import Session

from app.models.customer import Customer
from app.models.employee import Employee
from app.models.enums import OrderStatus
from app.models.order import Order

fake = Faker()


def seed_orders(session: Session):

    if session.query(Order).count() > 0:
        print("Orders already exist.")
        return

    customers = session.query(Customer).all()
    employees = session.query(Employee).all()

    for i in range(8000):

        order = Order(

            order_number=f"ORD{i+1:07}",

            customer_id=random.choice(customers).id,

            employee_id=random.choice(employees).id,

            order_status=random.choice(list(OrderStatus)),

            total_amount=Decimal("0.00"),

            order_date=fake.date_time_between(
                start_date="-2y",
                end_date="now",
            ),

        )

        session.add(order)

    session.commit()

    print("8000 Orders Inserted")