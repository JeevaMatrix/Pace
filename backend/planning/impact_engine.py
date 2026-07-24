"""
==========================================================
File : impact_engine.py

Purpose:
Calculates overall project impact
of approving a work item.

Author : Jeevanandh R
Project : PACE
==========================================================

Fix note (2026): sprint_plan is a dict keyed by ticket title —
{"Fix login bug": {"decision": "Current Sprint", ...}, "Add OAuth": {...}}
— produced by services/sprint_service.py's generate(), which builds one
explanation per ticket. The old code did sprint_plan["decision"], as if
this were a single flat plan with "decision" as a top-level key. It
never is; "decision" only ever exists nested under each ticket's own
title. That's a KeyError on every run that reaches this node with at
least one ticket, independent of which LLM provider is active — this
was pre-existing, not something the Gemini switch introduced.

Fixed to iterate every ticket's plan and treat impact as "how many
tickets didn't fit in the current sprint", listing which ones by name.
"""


class ImpactEngine:

    """
    Calculates project impact.
    """

    def evaluate(

        self,

        sprint_plan,

        dependency_analysis,

        project_health

    ):

        score = 0

        impacts = []

        # -----------------------------
        # Sprint Capacity
        # -----------------------------

        # sprint_plan: {ticket_title: {"decision": ..., ...}, ...}
        pushed_to_next_sprint = [
            title
            for title, plan in (sprint_plan or {}).items()
            if plan.get("decision") == "Next Sprint"
        ]

        if pushed_to_next_sprint:

            score += 25

            if len(pushed_to_next_sprint) == 1:
                impacts.append(
                    f'"{pushed_to_next_sprint[0]}" cannot fit into the current sprint.'
                )
            else:
                impacts.append(
                    f"{len(pushed_to_next_sprint)} tasks cannot fit into the current sprint: "
                    + ", ".join(pushed_to_next_sprint)
                )

        # -----------------------------
        # Dependency
        # -----------------------------

        affected = dependency_analysis.get(

            "affected_count",

            0

        )

        if affected > 0:

            score += affected * 10

            impacts.append(

                f"{affected} dependent task(s) affected."

            )

        # -----------------------------
        # Project Health
        # -----------------------------

        health = project_health.overall_health

        if health == "Critical":

            score += 40

            impacts.append(

                "Project health already critical."

            )

        elif health == "At Risk":

            score += 20

            impacts.append(

                "Project health is at risk."

            )

        # -----------------------------
        # Final Level
        # -----------------------------

        if score < 20:

            level = "Low"

        elif score < 50:

            level = "Medium"

        else:

            level = "High"

        return {

            "impact_score": score,

            "impact_level": level,

            "impacts": impacts

        }