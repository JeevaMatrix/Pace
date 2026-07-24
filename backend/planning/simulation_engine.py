"""
==========================================================
File : simulation_engine.py

Purpose:
Simulates the impact of adding
multiple approved tickets into a sprint.

Author : Jeevanandh R
Project : PACE
==========================================================
"""


class SimulationEngine:

    """
    Simulates sprint execution before
    tickets are pushed to Jira.
    """

    def simulate(

        self,

        sprint_capacity,

        sprint_used,

        approved_tickets

    ):

        total_story_points = 0

        for ticket in approved_tickets:

            total_story_points += ticket.get(

                "story_points",

                0

            )

        projected = sprint_used + total_story_points

        remaining = sprint_capacity - projected

        overflow = max(

            0,

            projected - sprint_capacity

        )

        return {

            "current_usage": sprint_used,

            "capacity": sprint_capacity,

            "approved_story_points": total_story_points,

            "projected_usage": projected,

            "remaining_capacity": remaining,

            "overflow": overflow,

            "within_capacity":

                projected <= sprint_capacity

        }