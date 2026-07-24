"""
==========================================================
File : sprint_planner.py

Purpose:
Enterprise AI Sprint Planner.

Combines

• Capacity Analysis
• Timeline Estimation
• Risk Analysis

to recommend the most suitable sprint.

Author : Jeevanandh R
Project : PACE
==========================================================
"""

from planning.capacity_analyzer import (
    CapacityAnalyzer
)

from planning.timeline_estimator import (
    TimelineEstimator
)

from planning.risk_estimator import (
    RiskEstimator
)


class SprintPlanner:

    """
    Enterprise Sprint Planning Engine.
    """

    def __init__(self):

        self.capacity = CapacityAnalyzer()

        self.timeline = TimelineEstimator()

        self.risk = RiskEstimator()

    # --------------------------------------------------

    def plan(

        self,

        sprint_name,

        sprint_capacity,

        sprint_used,

        story_points

    ):

        # ------------------------------------------
        # Capacity
        # ------------------------------------------

        capacity_result = self.capacity.analyze(

            sprint_capacity,

            sprint_used,

            story_points

        )

        # ------------------------------------------
        # Timeline
        # ------------------------------------------

        timeline_result = self.timeline.estimate(

            story_points

        )

        # ------------------------------------------
        # Risk
        # ------------------------------------------

        risk_result = self.risk.estimate(

            capacity_result,

            timeline_result

        )

        # ------------------------------------------
        # Decision
        # ------------------------------------------

        if capacity_result["fits"]:

            decision = "Current Sprint"

            recommended_sprint = sprint_name

        else:

            decision = "Next Sprint"

            current = int(

                sprint_name.split()[-1]

            )

            recommended_sprint = (

                f"Sprint {current + 1}"

            )

        return {

            "current_sprint": sprint_name,

            "recommended_sprint":

                recommended_sprint,

            "decision":

                decision,

            "capacity":

                capacity_result,

            "timeline":

                timeline_result,

            "risk":

                risk_result

        }