"""
Seed Employees
"""

import random

from faker import Faker

from sqlalchemy.orm import Session

from app.models.employee import Employee
from app.models.region import Region


fake = Faker()


DESIGNATIONS = [

    "Sales Executive",

    "Sales Manager",

    "Regional Manager",

    "Business Analyst",

    "Account Manager",

]


def seed_employees(session: Session):

    if session.query(Employee).count() > 0:
        print("Employees already exist.")
        return

    regions = session.query(Region).all()

    for i in range(50):

        employee = Employee(

            employee_code=f"EMP{i+1:04}",

            first_name=fake.first_name(),

            last_name=fake.last_name(),

            email=fake.unique.email(),

            phone=fake.phone_number(),

            designation=random.choice(DESIGNATIONS),

            hire_date=fake.date_between("-10y", "today"),

            region_id=random.choice(regions).id,

        )

        session.add(employee)

    session.commit()

    print("50 Employees Inserted")