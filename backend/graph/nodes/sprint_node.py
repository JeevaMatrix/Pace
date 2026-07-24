"""
==========================================================
Sprint Node

Assigns sprint recommendations
to generated tickets.

Author : Jeevanandh R
Project : PACE
==========================================================
"""

from services.sprint_service import (
    SprintService
)

service = SprintService()


def sprint_node(state):

    sprint_plan = service.generate(

        state["generated_tickets"]

    )

    state["sprint_plan"] = sprint_plan

    return state