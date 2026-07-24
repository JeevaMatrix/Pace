"""
==========================================================
File : health_routes.py

Purpose:
Provides health monitoring endpoints for PACE.

These endpoints allow developers,
administrators and deployment tools
to verify that the backend is running
correctly.

Future:

Additional checks can be added for

• Whisper
• Ollama
• Gemini
• Azure OpenAI
• Plane
• Jira
• Database
• Redis

without changing any other part
of the application.

Author : Jeevanandh R
Project : PACE
==========================================================
"""

# --------------------------------------------------------
# Imports
# --------------------------------------------------------

from fastapi import APIRouter

from integrations.project_management.provider_factory import (
    get_pm_provider
)

# --------------------------------------------------------
# Router
# --------------------------------------------------------

router = APIRouter()

# --------------------------------------------------------
# Health Check
# --------------------------------------------------------

@router.get(
    "/health"
)
def health():

    """
    Returns the current backend health.
    """

    provider = get_pm_provider()

    return {

        "status": "healthy",

        "backend": "running",

        "speech_engine": "available",

        "workflow": "ready",

        "project_management":

            provider.__class__.__name__

    }


# --------------------------------------------------------
# Ping
# --------------------------------------------------------

@router.get(
    "/ping"
)
def ping():

    """
    Lightweight endpoint used by
    frontend to verify connectivity.
    """

    return {

        "message": "pong"

    }