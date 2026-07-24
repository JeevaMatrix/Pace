"""
==========================================================
File : approval_service.py

Purpose:
Handles manager approval and creates
project management tickets only after
approval.

Author : Jeevanandh R
Project : PACE
==========================================================
"""

# --------------------------------------------------------
# Imports
# --------------------------------------------------------

from models.ticket_schema import TicketSchema

from services.ticket_service import TicketService

from bots.bot_service import BotService


# --------------------------------------------------------
# Service
# --------------------------------------------------------

ticket_service = TicketService()


# --------------------------------------------------------
# Approve Ticket
# --------------------------------------------------------

def approve_ticket(ticket_data: dict, current_user: dict):

    """
    Converts the received JSON into a
    TicketSchema object and pushes it
    to the configured PM tool — after
    checking the signed-in user is actually
    allowed to approve for this ticket's project.
    """

    project_id = ticket_data.get("project_id")
    if project_id is not None:
        try:
            project_id = int(project_id)
        except (TypeError, ValueError):
            # Legacy/unscoped path (routes/meeting_routes.py's older
            # single-tenant endpoint stamps the literal string "PACE"
            # rather than a real numeric project id) — nothing to check
            # an approver against, so fall back to the pre-fix behavior
            # of allowing any signed-in user, same as before project
            # scoping existed.
            project_id = None

    if project_id is not None:
        # Only enforced when the ticket is tied to a real project — tickets
        # created before project-scoping existed have no project_id and
        # fall back to "any signed-in user", same as before this fix.
        bot_service = BotService()
        if not bot_service.can_approve(project_id, current_user["id"]):
            raise PermissionError(
                "Only this project's manager (owner) or their designated "
                "approver can approve tickets."
            )

    # BUG FIX: TicketSchema(**ticket_data) used to blow up with a
    # TypeError whenever the frontend payload had any extra key the
    # dataclass didn't declare (e.g. a UI-only "id" field). Filter down
    # to known fields first so an unexpected extra key can't crash
    # approval — the dataclass's own required-field check still catches
    # genuinely missing data.
    known = TicketSchema.known_fields()
    filtered = {k: v for k, v in ticket_data.items() if k in known}

    ticket = TicketSchema(**filtered)

    created = ticket_service.create_ticket(ticket)

    # BUG FIX: approving a ticket never actually recorded that it had
    # been approved anywhere — reloading the page just showed the
    # meeting's full original ticket list again, approved ones
    # included. Now that each ticket carries the task_id it was
    # persisted as (see bot_service.process_upload), we can record the
    # approval against that row, and the meeting-detail endpoint
    # filters already-approved tickets out on load.
    if ticket.task_id is not None:
        try:
            bot_service = BotService()
            bot_service.record_task_approval(
                ticket.task_id,
                ai_assignee=ticket.assignee,
                manager_assignee=ticket.assignee,
            )
        except Exception as e:
            # Don't let a bookkeeping failure undo a ticket that was
            # already successfully created in the real PM tool.
            print(f"Ticket was created but couldn't record its approval: {e}")

    return created