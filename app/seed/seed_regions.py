"""
Seed Regions
"""

from sqlalchemy.orm import Session

from app.models.region import Region

REGIONS = [
    ("North", "India"),
    ("South", "India"),
    ("East", "India"),
    ("West", "India"),
    ("Central", "India"),
    ("North-East", "India"),
    ("North-West", "India"),
    ("South-East", "India"),
    ("South-West", "India"),
    ("International", "Global"),
]


def seed_regions(session: Session):

    if session.query(Region).count() > 0:
        print("Regions already exist.")
        return

    regions = [
        Region(
            region_name=name,
            country=country,
        )
        for name, country in REGIONS
    ]

    session.add_all(regions)

    session.commit()

    print(f"{len(regions)} Regions Inserted")