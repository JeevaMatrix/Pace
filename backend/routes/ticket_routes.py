"""
==========================================================
File : ticket_routes.py

Purpose:
Provides all Ticket APIs.

Responsibilities
----------------
• Create Single Ticket
• Create Multiple Tickets
• Push Approved Tickets
• Generate Ticket Payload

IMPORTANT

This router NEVER communicates directly
with Plane or Jira.

Everything goes through TicketService.

Author : Jeevanandh R
Project : PACE
==========================================================
"""

# --------------------------------------------------------
# Imports
# --------------------------------------------------------

from fastapi import APIRouter
from fastapi import HTTPException
from fastapi import Body

from services.ticket_service import TicketService
from models.ticket_request import TicketRequest

# --------------------------------------------------------
# Router
# --------------------------------------------------------

router = APIRouter()

ticket_service = TicketService()

# --------------------------------------------------------
# Create Single Ticket
# --------------------------------------------------------

@router.post("/create-ticket")
def create_ticket(

    request: TicketRequest

):

    try:

        ticket = ticket_service.create_ticket(

            task=request.task,

            assignee=request.assignee,

            priority=request.priority,

            acceptance_criteria=request.acceptance_criteria

        )

        return {

            "success": True,

            "ticket": ticket

        }

    except Exception as e:

        raise HTTPException(

            status_code=500,

            detail=str(e)

        )


# --------------------------------------------------------
# Create Multiple Tickets
# --------------------------------------------------------

@router.post("/create-multiple-tickets")
def create_multiple_tickets(

    tickets: list = Body(...)

):

    try:

        created = ticket_service.create_multiple_tickets(

            tickets

        )

        return {

            "success": True,

            "created_tickets": created

        }

    except Exception as e:

        raise HTTPException(

            status_code=500,

            detail=str(e)

        )


# --------------------------------------------------------
# Push Approved Tickets
# --------------------------------------------------------

@router.post("/push-tickets")
def push_tickets(

    payload: dict = Body(...)

):

    """
    Receives

    {
        "tickets":[ ... ]
    }

    from the React frontend.
    """

    try:

        tickets = payload.get(

            "tickets",

            []

        )

        created = ticket_service.create_multiple_tickets(

            tickets

        )

        return {

            "success": True,

            "provider": "Plane",

            "created_tickets": created

        }

    except Exception as e:

        raise HTTPException(

            status_code=500,

            detail=str(e)

        )


# --------------------------------------------------------
# Generate Ticket Payload
# --------------------------------------------------------

@router.post("/generate-ticket")
def generate_ticket(

    request: TicketRequest

):

    return {

        "Task":

            request.task,

        "Assignee":

            request.assignee,

        "Priority":

            request.priority,

        "Acceptance_Criteria":

            request.acceptance_criteria

    }