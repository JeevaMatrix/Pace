"""
==========================================================
Timeline Estimator

Author : Jeevanandh R
==========================================================
"""


class TimelineEstimator:

    """
    Estimates completion time based
    on story points.
    """

    def estimate(

        self,

        story_points

    ):

        if story_points <= 2:

            days = 1

        elif story_points <= 5:

            days = 3

        elif story_points <= 8:

            days = 5

        elif story_points <= 13:

            days = 8

        else:

            days = 12

        return {

            "estimated_days": days

        }