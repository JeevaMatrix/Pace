"""
==========================================================
Impact Node

Purpose:
Evaluates the impact of the generated
work items on the project.

Author : Jeevanandh R
Project : PACE
==========================================================
"""

from planning.impact_service import (
    ImpactService
)

service = ImpactService()


def impact_node(state):

    """
    Executes Impact Analysis.
    """

    impact = service.evaluate(

        sprint_plan=state["sprint_plan"],

        dependency_analysis=state["dependency_analysis"],

        project_health=state["project_health"]

    )

    state["impact_analysis"] = impact

    return state