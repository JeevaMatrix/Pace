"""
==========================================================
File : main.py

Purpose:
Entry point for the PACE Backend.

Responsibilities
----------------
• Create FastAPI application
• Configure Middleware
• Initialize Database
• Register Routers

Business logic DOES NOT belong here.

Author : Jeevanandh R
Project : PACE
==========================================================
"""

# --------------------------------------------------------
# Imports
# --------------------------------------------------------

from contextlib import asynccontextmanager

from fastapi import FastAPI

from fastapi.middleware.cors import (
    CORSMiddleware
)

from database.database import Database

# --------------------------------------------------------
# Route Imports
# --------------------------------------------------------

from routes.meeting_routes import (
    router as meeting_router
)

from routes.approval_routes import (
    router as approval_router
)

from routes.ticket_routes import (
    router as ticket_router
)

from routes.provider_routes import (
    router as provider_router
)

from routes.health_routes import (
    router as health_router
)

from routes.meeting_history_routes import (
    router as meeting_history_router
)

from routes.audit_routes import (
    router as audit_router
)

from auth.auth_routes import (
    router as auth_router
)

from bots.bot_routes import (
    router as bot_router
)

# --------------------------------------------------------
# Database Lifecycle
# --------------------------------------------------------

database = Database()


@asynccontextmanager
async def lifespan(app: FastAPI):

    print("\n===================================")
    print("Starting PACE Backend...")
    print("===================================\n")

    database.initialize()

    yield

    print("\n===================================")
    print("Stopping PACE Backend...")
    print("===================================\n")


# --------------------------------------------------------
# FastAPI App
# --------------------------------------------------------

app = FastAPI(

    title="PACE Backend",

    version="2.0.0",

    description="Project Automation & Coordination Engine",

    lifespan=lifespan

)

# --------------------------------------------------------
# Global exception logging
# --------------------------------------------------------
# Without this, an unhandled exception in a route just becomes a bare
# "500 Internal Server Error" in the uvicorn access log with NO
# traceback printed anywhere — which is exactly what made a couple of
# these bugs hard to pin down. This guarantees every 500 prints its
# full stack trace to the terminal before responding, without changing
# what the client receives.

import traceback
from fastapi import Request
from fastapi.responses import JSONResponse


@app.exception_handler(Exception)
async def log_unhandled_exceptions(request: Request, exc: Exception):
    print(f"\n{'=' * 60}")
    print(f"UNHANDLED EXCEPTION on {request.method} {request.url.path}")
    print('=' * 60)
    traceback.print_exception(type(exc), exc, exc.__traceback__)
    print('=' * 60 + "\n")
    return JSONResponse(
        status_code=500,
        content={"detail": f"{type(exc).__name__}: {exc}"},
    )

# --------------------------------------------------------
# CORS
# --------------------------------------------------------

app.add_middleware(

    CORSMiddleware,

    allow_origins=[

        "http://localhost:5173",

        "http://localhost:3000"

    ],

    allow_credentials=True,

    allow_methods=["*"],

    allow_headers=["*"]

)

# --------------------------------------------------------
# Register Routers
# --------------------------------------------------------

app.include_router(

    health_router,

    prefix="/api",

    tags=["Health"]

)

app.include_router(

    meeting_router,

    prefix="/api",

    tags=["Meeting"]

)

app.include_router(

    approval_router,

    prefix="/api",

    tags=["Approval"]

)

app.include_router(

    ticket_router,

    prefix="/api",

    tags=["Tickets"]

)

app.include_router(

    provider_router,

    prefix="/api",

    tags=["Project Management"]

)

app.include_router(

    meeting_history_router,

    prefix="/api",

    tags=["Meeting History"]

)

app.include_router(

    audit_router,

    prefix="/api",

    tags=["Audit"]

)

app.include_router(

    auth_router,

    prefix="/api",

    tags=["Auth"]

)

app.include_router(

    bot_router,

    prefix="/api",

    tags=["Bots"]

)

# --------------------------------------------------------
# Root Endpoint
# --------------------------------------------------------

@app.get("/")

def home():

    """
    Root endpoint.
    """

    return {

        "application": "PACE",

        "status": "Running",

        "version": "2.0.0",

        "architecture": "LangGraph",

        "api": "/docs"

    }