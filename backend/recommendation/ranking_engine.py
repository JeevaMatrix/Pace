"""
==========================================================
File : ranking_engine.py

Purpose:
Ranks AI recommendation candidates.

Responsibilities

• Sort candidates
• Select primary recommendation
• Select alternatives
• Generate ranking metadata

Author : Jeevanandh R
Project : PACE
==========================================================
"""


class RankingEngine:

    """
    Responsible for ranking AI
    recommendations.
    """

    def __init__(self):

        pass

    # --------------------------------------------------

    def rank(

        self,

        scored_candidates,

        TOP_RECOMMENDATIONS=3

    ):

        if not scored_candidates:

            return {

                "recommended": None,

                "ranking": [],

                "statistics": {}

            }

        # ---------------------------------------
        # Highest score first
        # ---------------------------------------

        scored_candidates.sort(

            key=lambda x: x["FinalScore"],

            reverse=True

        )

        # ---------------------------------------
        # Ranking Position
        # ---------------------------------------

        for index, candidate in enumerate(

            scored_candidates,

            start=1

        ):

            candidate["Rank"] = index

        # ---------------------------------------
        # Top N
        # ---------------------------------------

        ranking = scored_candidates[:TOP_RECOMMENDATIONS]

        # ---------------------------------------
        # Statistics
        # ---------------------------------------

        statistics = {

            "TotalCandidates": len(

                scored_candidates

            ),

            "AverageScore": round(

                sum(

                    c["FinalScore"]

                    for c in scored_candidates

                )

                /

                len(scored_candidates),

                2

            ),

            "HighestScore":

                scored_candidates[0]["FinalScore"],

            "LowestScore":

                scored_candidates[-1]["FinalScore"]

        }

        return {

            "recommended":

                ranking[0],

            "ranking":

                ranking,

            "statistics":

                statistics

        }