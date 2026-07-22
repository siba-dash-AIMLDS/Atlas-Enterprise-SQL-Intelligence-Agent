from app.database.session import SessionLocal

from app.seed.seed_regions import seed_regions
from app.seed.seed_categories import seed_categories
from app.seed.seed_suppliers import seed_suppliers
from app.seed.seed_employees import seed_employees
from app.seed.seed_customers import seed_customers
from app.seed.seed_products import seed_products
from app.seed.seed_inventory import seed_inventory
from app.seed.seed_orders import seed_orders
from app.seed.seed_order_items import seed_order_items
from app.seed.seed_payments import seed_payments


def execute_seed(name, func, session):
    print(f"\n{'='*60}")
    print(f"Running : {name}")
    print(f"{'='*60}")

    try:
        func(session)
        print(f"✓ {name} completed successfully")

    except Exception as ex:
        session.rollback()
        print(f"✗ ERROR in {name}")
        raise ex


def main():

    session = SessionLocal()

    try:

        execute_seed("Regions", seed_regions, session)
        execute_seed("Categories", seed_categories, session)
        execute_seed("Suppliers", seed_suppliers, session)
        execute_seed("Employees", seed_employees, session)
        execute_seed("Customers", seed_customers, session)
        execute_seed("Products", seed_products, session)
        execute_seed("Inventory", seed_inventory, session)
        execute_seed("Orders", seed_orders, session)
        execute_seed("Order Items", seed_order_items, session)
        execute_seed("Payments", seed_payments, session)

        print("\nDatabase Successfully Seeded.")

    finally:
        session.close()


if __name__ == "__main__":
    main()