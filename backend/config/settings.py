"""
==========================================================
File : settings.py

Purpose:
Central configuration file for the PACE backend.

This file loads all environment variables and
provides a single place to access application
configuration.

Instead of calling

    os.getenv(...)

throughout the project,

all modules should import values from here.

This keeps configuration centralized and makes
future changes much easier.

Author : Jeevanandh R
Project : PACE
==========================================================
"""

# --------------------------------------------------------
# Imports
# --------------------------------------------------------

import os

from dotenv import load_dotenv


# --------------------------------------------------------
# Load Environment Variables
# --------------------------------------------------------

load_dotenv()


# ========================================================
# Project Management
# ========================================================

PM_PROVIDER = os.getenv(

    "PM_PROVIDER",

    "plane"  # MODIFIED (plan update): demo uses Plane; switch to "jira" for production

)

PLANE_API_KEY = os.getenv(

    "PLANE_API_KEY"

)

PLANE_WORKSPACE = os.getenv(

    "PLANE_WORKSPACE"

)

PLANE_PROJECT_ID = os.getenv(

    "PLANE_PROJECT_ID"

)


# ========================================================
# LLM
# ========================================================

LLM_PROVIDER = os.getenv(

    "LLM_PROVIDER",

    "ollama"

)


# ========================================================
# Future Azure
# ========================================================

AZURE_API_KEY = os.getenv(

    "AZURE_API_KEY"

)

AZURE_ENDPOINT = os.getenv(

    "AZURE_ENDPOINT"

)


# ========================================================
# Future Teams
# ========================================================

GRAPH_CLIENT_ID = os.getenv(

    "GRAPH_CLIENT_ID"

)

GRAPH_CLIENT_SECRET = os.getenv(

    "GRAPH_CLIENT_SECRET"

)

GRAPH_TENANT_ID = os.getenv(

    "GRAPH_TENANT_ID"

)
# --------------------------------------------------------
# Jira Configuration
# --------------------------------------------------------

JIRA_BASE_URL = os.getenv(

    "JIRA_BASE_URL",

    ""

)

JIRA_EMAIL = os.getenv(

    "JIRA_EMAIL",

    ""

)

JIRA_API_TOKEN = os.getenv(

    "JIRA_API_TOKEN",

    ""

)

JIRA_PROJECT_KEY = os.getenv(

    "JIRA_PROJECT_KEY",

    ""
)

# NOTE: Gemini config intentionally NOT centralized here. llm/gemini_provider.py
# reads GEMINI_API_KEY directly and auto-discovers a working model from
# your key's actual available models instead of a hardcoded name (see
# that file for why — three hardcoded guesses broke three different
# ways). These used to live here pinned to gemini-2.5-flash and the
# native-audio model that never worked with generateContent at all;
# removed so nothing gets tempted to import a stale value from here again.