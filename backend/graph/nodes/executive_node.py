"""
==========================================================
Executive Node

Purpose:
Generates the final AI executive
decision.

Author : Jeevanandh R
Project : PACE
==========================================================
"""

from executive.executive_service import (
    ExecutiveService
)

service = ExecutiveService()


def executive_node(state):

    """
    Executes Executive Decision.
    """

    executive = service.evaluate(

        project_health=state["project_health"],

        sprint_plan=state["sprint_plan"],

        impact=state["impact_analysis"],

        recommendation=state["recommendations"]

    )

    state["executive_decision"] = executive

    return state