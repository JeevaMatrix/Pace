"""
==========================================================
Impact Reasoning
==========================================================
"""


class ImpactReasoning:

    def generate(

        self,

        impact

    ):

        reasons = []

        reasons.extend(

            impact["impacts"]

        )

        if impact["impact_level"] == "Low":

            reasons.append(

                "Minimal effect on project delivery."

            )

        elif impact["impact_level"] == "Medium":

            reasons.append(

                "Manager review recommended."

            )

        else:

            reasons.append(

                "Strongly recommend reassessing sprint plan."

            )

        return reasons