"""
==========================================================
Dependency Reasoning

Author : Jeevanandh R
==========================================================
"""


class DependencyReasoning:

    def explain(

        self,

        analysis

    ):

        reasons = []

        if analysis["affected_count"] == 0:

            reasons.append(

                "No downstream dependencies."

            )

        else:

            reasons.append(

                f"{analysis['affected_count']} downstream task(s) depend on this work."

            )

            for task in analysis[

                "affected_tasks"

            ]:

                reasons.append(

                    f"May delay '{task}'."

                )

        return reasons