"""
=========================================================
Enterprise AI Framework

Health Check API

Author : Siba Prasad Dash
=========================================================
"""

from datetime import datetime

from fastapi import APIRouter

router = APIRouter(
    prefix="/health",
)


@router.get("/")
def health():
    """
    Application Health Check
    """

    return {

        "application":
            "Atlas Enterprise SQL Intelligence Agent",

        "status":
            "Healthy",

        "version":
            "1.0",

        "timestamp":
            datetime.utcnow(),

    }