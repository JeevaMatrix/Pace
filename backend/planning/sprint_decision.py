"""
==========================================================
File : sprint_decision.py

Purpose:
Generates human-readable planning
decisions for managers.

Author : Jeevanandh R
Project : PACE
==========================================================
"""


class SprintDecision:

    """
    Converts planning results into
    manager-friendly explanations.
    """

    def explain(

        self,

        plan

    ):

        capacity = plan["capacity"]

        risk = plan["risk"]

        timeline = plan["timeline"]

        reasons = []

        if capacity["fits"]:

            reasons.append(

                "The task fits within the remaining sprint capacity."

            )

        else:

            reasons.append(

                "Current sprint capacity is insufficient."

            )

            reasons.append(

                f"Remaining Capacity: {capacity['remaining']} SP"

            )

            reasons.append(

                f"Required Story Points: {capacity['story_points']} SP"

            )

        reasons.append(

            f"Estimated Development Time: {timeline['estimated_days']} day(s)."

        )

        reasons.append(

            f"Risk Level: {risk['risk_level']}."

        )

        return {

            "recommended_sprint":

                plan["recommended_sprint"],

            "decision":

                plan["decision"],

            "reasoning":

                reasons

        }