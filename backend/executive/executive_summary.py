"""
==========================================================
Executive Summary
==========================================================
"""


class ExecutiveSummary:

    """
    Creates an executive dashboard
    summary.
    """

    def create(

        self,

        executive

    ):

        return {

            "Decision":

                executive["decision"],

            "Priority":

                executive["priority"],

            "Confidence":

                executive["confidence"]

        }