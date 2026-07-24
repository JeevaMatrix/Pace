"""
==========================================================
Impact Analyzer
==========================================================
"""


class ImpactAnalyzer:

    def summarize(

        self,

        impact

    ):

        return {

            "score":

                impact["impact_score"],

            "level":

                impact["impact_level"]

        }