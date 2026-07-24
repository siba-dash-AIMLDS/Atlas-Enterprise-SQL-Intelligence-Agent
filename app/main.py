"""
=========================================================
Enterprise AI Framework

Atlas Enterprise SQL Intelligence Agent

Main FastAPI Application

Author : Siba Prasad Dash
=========================================================
"""

from fastapi import FastAPI

from app.api.router import api_router

app = FastAPI(

    title="Atlas Enterprise SQL Intelligence Agent",

    description=(
        "Enterprise AI SQL Intelligence Platform"
    ),

    version="1.0",

    docs_url="/docs",

    redoc_url="/redoc",

)

app.include_router(api_router)


@app.get("/")
def root():
    """
    Root Endpoint
    """

    return {

        "message":
            "Welcome to Atlas Enterprise SQL Intelligence Agent",

        "swagger":
            "/docs",

        "redoc":
            "/redoc",

    }