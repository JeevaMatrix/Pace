"""
==========================================================
Optimization Engine

Purpose:
Suggests which tickets should be moved
to the next sprint.

Author : Jeevanandh R
==========================================================
"""


class OptimizationEngine:

    """
    Suggests sprint optimizations.
    """

    def optimize(

        self,

        approved_tickets,

        overflow

    ):

        if overflow <= 0:

            return []

        tickets = sorted(

            approved_tickets,

            key=lambda x:

                x.get(

                    "story_points",

                    0

                ),

            reverse=True

        )

        moved = []

        freed = 0

        for ticket in tickets:

            moved.append(

                ticket["summary"]

            )

            freed += ticket["story_points"]

            if freed >= overflow:

                break

        return moved