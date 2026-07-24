"""
==========================================================
Ticket Node

Author : Jeevanandh R
==========================================================
"""

from agents.ticket_generation_agent import (

    generate_ticket

)


def ticket_node(state):

    generated_tickets = []

    acceptance = []

    tasks = state.get("tasks") or ""

    if not tasks:
        return {"generated_tickets": [], "acceptance_criteria": []}

    for line in tasks.split("\n"):

        if "Task:" not in line:

            continue

        task = (

            line.split("|")[0]

            .replace("Task:", "")

            .strip()

        )

        ticket = generate_ticket(

            task

        )

        ticket.priority = ticket.priority.lower()

        # Needed so /approve can check the signed-in user is actually
        # this project's owner/approver — without this, every ticket
        # had project_id=None and the approval check silently skipped
        # (see services/approval_service.approve_ticket).
        ticket.project_id = state.get("project_id")

        generated_tickets.append(

            ticket

        )

        acceptance.append(

            {

                "Task": ticket.summary,

                "Acceptance_Criteria":

                    "\n".join(

                        ticket.acceptance_criteria

                    )

            }

        )

    state["generated_tickets"] = generated_tickets

    state["acceptance_criteria"] = acceptance

    return state