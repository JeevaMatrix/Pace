"""
==========================================================
File : executive_engine.py

Purpose:
Combines outputs from all AI engines
to produce a single executive decision.

Author : Jeevanandh R
Project : PACE
==========================================================

Fix note (2026): same shape bug as planning/impact_engine.py had —
sprint_plan is {ticket_title: {"decision": ..., ...}, ...}, not a flat
dict with "decision" as a top-level key. sprint_plan["decision"] KeyErrors
on any run with at least one ticket, regardless of LLM provider.
"""


class ExecutiveEngine:

    """
    Enterprise Executive AI Engine.
    """

    def evaluate(

        self,

        project_health,

        sprint_plan,

        impact,

        recommendation

    ):

        decision = "Approve"

        priority = "Normal"

        confidence = recommendation.get(

            "confidence",

            80

        )

        reasons = []

        # ------------------------------------
        # Project Health
        # ------------------------------------

        if project_health.overall_health == "Critical":

            decision = "Review"

            priority = "High"

            reasons.append(

                "Project health is critical."

            )

        elif project_health.overall_health == "At Risk":

            reasons.append(

                "Project health requires attention."

            )

        # ------------------------------------
        # Sprint
        # ------------------------------------

        pushed_to_next_sprint = [
            title
            for title, plan in (sprint_plan or {}).items()
            if plan.get("decision") == "Next Sprint"
        ]

        if pushed_to_next_sprint:

            decision = "Move"

            priority = "Medium"

            reasons.append(

                "Current sprint capacity exceeded."

            )

        # ------------------------------------
        # Impact
        # ------------------------------------

        if impact["impact_level"] == "High":

            decision = "Review"

            priority = "High"

            reasons.append(

                "High project impact predicted."

            )

        return {

            "decision": decision,

            "priority": priority,

            "confidence": confidence,

            "reasons": reasons

        }