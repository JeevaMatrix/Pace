"""
==========================================================
Project Health Node

Purpose:
Calculates the current health
of the project.

Author : Jeevanandh R
Project : PACE
==========================================================
"""

from services.project_health_service import (
    ProjectHealthService
)

service = ProjectHealthService()


def project_health_node(state):

    """
    Executes Project Health Analysis.
    """

    # ------------------------------------------
    # Sprint Metrics
    #
    # Currently uses default values.
    # Later these will come from
    # Jira / Azure DevOps.
    # ------------------------------------------

    sprint_metrics = {

        "completion": state.get(
            "sprint_metrics",
            {}
        ).get(
            "completion",
            72
        ),

        "workload": state.get(
            "sprint_metrics",
            {}
        ).get(
            "workload",
            81
        )

    }

    # ------------------------------------------
    # Generate Project Health
    # ------------------------------------------

    health = service.generate(

        sprint_metrics=sprint_metrics,

        recommendations=state["recommendations"],

        tickets=state["generated_tickets"]

    )

    state["project_health"] = health

    return state