"""
==========================================================
File : capacity_analyzer.py

Purpose:
Analyzes sprint capacity before
placing a ticket into a sprint.

Author : Jeevanandh R
Project : PACE
==========================================================
"""


class CapacityAnalyzer:

    """
    Determines whether a ticket can
    fit into the current sprint.
    """

    def __init__(self):

        pass

    # --------------------------------------------------

    def analyze(

        self,

        sprint_capacity,

        sprint_used,

        story_points

    ):

        remaining = sprint_capacity - sprint_used

        fits = remaining >= story_points

        return {

            "capacity": sprint_capacity,

            "used": sprint_used,

            "remaining": remaining,

            "story_points": story_points,

            "fits": fits

        }