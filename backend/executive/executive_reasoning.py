"""
==========================================================
Executive Reasoning
==========================================================
"""


class ExecutiveReasoning:

    """
    Produces business-friendly
    explanations.
    """

    def generate(

        self,

        executive

    ):

        summary = []

        summary.extend(

            executive["reasons"]

        )

        if executive["decision"] == "Approve":

            summary.append(

                "AI recommends immediate approval."

            )

        elif executive["decision"] == "Move":

            summary.append(

                "Move this work to the next sprint."

            )

        else:

            summary.append(

                "Manager review is strongly recommended."

            )

        return summary