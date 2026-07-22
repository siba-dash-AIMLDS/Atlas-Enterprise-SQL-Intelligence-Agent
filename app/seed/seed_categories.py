"""
Seed Categories
"""

from sqlalchemy.orm import Session

from app.models.category import Category


CATEGORIES = [
    ("Electronics", "Electronic devices and accessories"),
    ("Computers", "Desktop and Laptop Computers"),
    ("Networking", "Networking Equipment"),
    ("Storage", "Storage Devices"),
    ("Printers", "Printers and Scanners"),
    ("Accessories", "Computer Accessories"),
    ("Furniture", "Office Furniture"),
    ("Office Supplies", "Office Consumables"),
    ("Software", "Enterprise Software"),
    ("Cloud", "Cloud Services"),
    ("Security", "Cyber Security Products"),
    ("Services", "Professional Services"),
]


def seed_categories(session: Session):

    if session.query(Category).count() > 0:
        print("Categories already exist.")
        return

    categories = [
        Category(
            category_name=name,
            description=description,
        )
        for name, description in CATEGORIES
    ]

    session.add_all(categories)

    session.commit()

    print(f"{len(categories)} Categories Inserted")