"""
==========================================================
File : confidence_engine.py

Purpose:
Calculates AI confidence for the
recommendation.

Confidence is NOT the same as the
recommendation score.

Author : Jeevanandh R
Project : PACE
==========================================================
"""


class ConfidenceEngine:

    """
    Calculates confidence for
    recommendation results.
    """

    def __init__(self):

        pass

    # --------------------------------------------------

    def calculate(

        self,

        ranking

    ):

        if len(ranking) == 0:

            return 0

        # -------------------------------
        # Only one candidate
        # -------------------------------

        if len(ranking) == 1:

            return 100.0

        best = ranking[0]["FinalScore"]

        second = ranking[1]["FinalScore"]

        gap = best - second

        # ---------------------------------
        # Confidence based on score gap
        # ---------------------------------

        if gap >= 20:

            confidence = 98

        elif gap >= 15:

            confidence = 94

        elif gap >= 10:

            confidence = 90

        elif gap >= 7:

            confidence = 85

        elif gap >= 5:

            confidence = 80

        elif gap >= 3:

            confidence = 72

        else:

            confidence = 60

        return round(confidence, 1)