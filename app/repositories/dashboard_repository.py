from sqlalchemy import func

from app.models.customer import Customer
from app.models.employee import Employee
from app.models.order import Order
from app.models.payment import Payment
from app.models.product import Product


class DashboardRepository:

    def __init__(self, session):

        self.session = session

    def dashboard(self):

        return {

            "customers":
                self.session.query(
                    func.count(Customer.id)
                ).scalar(),

            "employees":
                self.session.query(
                    func.count(Employee.id)
                ).scalar(),

            "products":
                self.session.query(
                    func.count(Product.id)
                ).scalar(),

            "orders":
                self.session.query(
                    func.count(Order.id)
                ).scalar(),

            "payments":
                self.session.query(
                    func.count(Payment.id)
                ).scalar(),

            "revenue":
                self.session.query(
                    func.sum(Order.total_amount)
                ).scalar(),

        }