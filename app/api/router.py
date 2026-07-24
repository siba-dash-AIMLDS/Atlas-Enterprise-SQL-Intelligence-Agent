"""
=========================================================
Enterprise AI Framework

Master API Router

Author : Siba Prasad Dash
=========================================================
"""

from fastapi import APIRouter

from app.api.health import router as health_router

# Future Routers
#
from app.api.customer_api import router as customer_router
from app.api.employee_api import router as employee_router
from app.api.product_api import router as product_router
from app.api.inventory_api import router as inventory_router
from app.api.order_api import router as order_router
from app.api.payment_api import router as payment_router
from app.api.analytics_api import router as analytics_router

api_router = APIRouter()

api_router.include_router(
    health_router,
    tags=["Health"],
)

# Uncomment as each router is completed.
#
api_router.include_router(customer_router)
api_router.include_router(employee_router)
api_router.include_router(product_router)
api_router.include_router(inventory_router)
api_router.include_router(order_router)
api_router.include_router(payment_router)
api_router.include_router(analytics_router)