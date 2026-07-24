"""
==========================================================
File : approval_routes.py

Purpose:
Routes responsible for manager approval.

Author : Jeevanandh R
Project : PACE
==========================================================
"""

# --------------------------------------------------------
# Imports
# --------------------------------------------------------

from fastapi import APIRouter, Depends, HTTPException

from services.approval_service import (
    approve_ticket
)

from auth.auth_dependency import get_current_user

# --------------------------------------------------------
# Router
# --------------------------------------------------------
# BUG FIX: this router previously had its own `prefix="/approval"`, but
# main.py already mounts every router under `/api` — so this endpoint
# actually lived at /api/approval/approve, while the frontend (and every
# other router in this app) calls /api/approve. That mismatch meant
# ticket approval 404'd every time. Removed the extra prefix so this
# matches the pattern every other router file uses.

router = APIRouter()

# --------------------------------------------------------
# Approve Ticket
# --------------------------------------------------------

@router.post("/approve")
def approve(ticket: dict, current_user: dict = Depends(get_current_user)):
    """
    Receives a TicketSchema JSON from the frontend and creates a ticket
    in the configured Project Management tool — but only if the signed-in
    user is allowed to approve tickets for that ticket's project (the
    project owner/manager, or whoever they've delegated to). Previously
    this endpoint had no auth at all and would create a real Jira/Plane
    ticket for anyone who could reach the API.
    """

    try:
        created_ticket = approve_ticket(ticket, current_user)
    except PermissionError as e:
        raise HTTPException(status_code=403, detail=str(e))
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

    return {

        "success": True,

        "ticket": created_ticket

    }