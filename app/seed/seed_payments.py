"""
Seed Payments
"""

import random

from faker import Faker
from sqlalchemy.orm import Session

from app.models.enums import PaymentMethod
from app.models.enums import PaymentStatus
from app.models.order import Order
from app.models.payment import Payment

fake = Faker()


def seed_payments(session: Session):

    if session.query(Payment).count() > 0:
        print("Payments already exist.")
        return

    orders = session.query(Order).all()

    for i, order in enumerate(orders):

        payment = Payment(

            order_id=order.id,

            payment_reference=f"PAY{i+1:08}",

            payment_method=random.choice(
                list(PaymentMethod)
            ),

            payment_status=random.choice(
                list(PaymentStatus)
            ),

            amount=order.total_amount,

            payment_date=fake.date_time_between(
                start_date=order.order_date,
                end_date="now",
            ),

        )

        session.add(payment)

    session.commit()

    print("Payments Inserted")