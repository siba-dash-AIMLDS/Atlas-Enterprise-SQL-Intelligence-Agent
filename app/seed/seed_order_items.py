"""
Seed Order Items
"""

import random
from decimal import Decimal

from sqlalchemy.orm import Session

from app.models.inventory import Inventory
from app.models.order import Order
from app.models.order_item import OrderItem
from app.models.product import Product


def seed_order_items(session: Session):

    try:
        if session.query(OrderItem).count() > 0:
            print(session.query(OrderItem).count())
            print("Order Items already exist.")
            return

        products = session.query(Product).all()
        orders = session.query(Order).all()
        print(f"Orders Found : {len(orders)}")

        for order in orders:

            total = Decimal("0.00")

            count = random.randint(1, 5)

            selected = random.sample(products, count)

            for product in selected:

                qty = random.randint(1, 5)

                line_total = product.unit_price * qty

                item = OrderItem(

                    order_id=order.id,

                    product_id=product.id,

                    quantity=qty,

                    unit_price=product.unit_price,

                    line_total=line_total,

                )

                session.add(item)

                total += line_total

                inventory = session.query(Inventory).filter_by(
                    product_id=product.id
                ).first()

                if inventory:

                    inventory.quantity_in_stock = max(
                        0,
                        inventory.quantity_in_stock - qty,
                    )

            order.total_amount = total

            print("About to Commit Order Items...")

            session.commit()

            print("Order Items Created Successfully")

    except Exception as ex:
            session.rollback()
            print("\nERROR OCCURRED\n")
            print(type(ex))
            print(ex)
            raise