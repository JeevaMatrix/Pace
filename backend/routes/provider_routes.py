"""
==========================================================
File : provider_routes.py

Purpose:
Provides Project Management related APIs.

This router is completely independent of the
underlying PM platform.

Current Provider
----------------
Plane

Future Providers
----------------
Jira
Azure DevOps
GitHub Projects
ClickUp

No frontend changes are required when switching
providers.

Author : Jeevanandh R
Project : PACE
==========================================================
"""

# --------------------------------------------------------
# Imports
# --------------------------------------------------------

from fastapi import APIRouter
from fastapi import HTTPException

from integrations.project_management.provider_factory import (
    get_pm_provider
)

# --------------------------------------------------------
# Router
# --------------------------------------------------------

router = APIRouter()

# --------------------------------------------------------
# Current Provider
# --------------------------------------------------------

@router.get(
    "/provider"
)
def get_provider():

    """
    Returns the currently active
    Project Management provider.
    """

    provider = get_pm_provider()

    return {

        "provider":

            provider.__class__.__name__

    }


# --------------------------------------------------------
# Get All Projects
# --------------------------------------------------------

@router.get(
    "/project-management/projects"
)
def get_pm_projects():

    """
    Returns all available projects
    from the configured PM tool.
    """

    provider = get_pm_provider()

    try:

        return provider.get_projects()

    except Exception as e:

        raise HTTPException(

            status_code=500,

            detail=str(e)

        )


# --------------------------------------------------------
# Get Single Issue
# --------------------------------------------------------

@router.get(
    "/issues/{issue_id}"
)
def get_issue(

    issue_id: str

):

    """
    Returns details for a single issue.
    """

    provider = get_pm_provider()

    try:

        return provider.get_issue(

            issue_id

        )

    except Exception as e:

        raise HTTPException(

            status_code=500,

            detail=str(e)

        )


# --------------------------------------------------------
# Update Issue
# --------------------------------------------------------

@router.patch(
    "/issues/{issue_id}"
)
def update_issue(

    issue_id: str,

    data: dict

):

    """
    Updates an issue.
    """

    provider = get_pm_provider()

    try:

        return provider.update_issue(

            issue_id,

            data

        )

    except Exception as e:

        raise HTTPException(

            status_code=500,

            detail=str(e)

        )


# --------------------------------------------------------
# Close Issue
# --------------------------------------------------------

@router.post(
    "/issues/{issue_id}/close"
)
def close_issue(

    issue_id: str

):

    """
    Closes an issue.

    Currently only implemented
    for supported providers.
    """

    provider = get_pm_provider()

    try:

        return provider.close_issue(

            issue_id

        )

    except Exception as e:

        raise HTTPException(

            status_code=500,

            detail=str(e)

        )