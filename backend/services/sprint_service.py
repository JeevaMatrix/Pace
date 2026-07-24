"""
==========================================================
File : sprint_service.py

Purpose:
Coordinates Sprint Planning.

Acts as the service layer between
LangGraph and the Planning module.

Author : Jeevanandh R
Project : PACE
==========================================================
"""

from planning.sprint_planner import SprintPlanner
from planning.sprint_decision import SprintDecision

from repositories.sprint_repository import (
    SprintRepository
)


class SprintService:

    """
    Coordinates sprint planning.
    """

    def __init__(self):

        self.planner = SprintPlanner()

        self.decision = SprintDecision()

        self.repository = SprintRepository()

    # --------------------------------------------------

    def generate(

        self,

        tickets

    ):

        sprint = self.repository.get_active_sprint()

        sprint_plan = {}

        for ticket in tickets:

            story_points = getattr(

                ticket,

                "story_points",

                3

            )

            plan = self.planner.plan(

                sprint_name=sprint.name,

                sprint_capacity=sprint.capacity,

                sprint_used=sprint.used_capacity,

                story_points=story_points

            )

            explanation = self.decision.explain(

                plan

            )

            ticket.sprint = explanation[

                "recommended_sprint"

            ]

            sprint_plan[

                ticket.title

            ] = explanation

        return sprint_plan